"""
External evaluation: independent corpora and an independent open-source baseline.

Study A (labelled): ai4privacy/pii-masking-300k, English validation split.
    Externally authored, span-annotated PII. Prompt-level recall of PRANIDHI,
    PRANIDHI's prohibition-only variant (shared detector) and Microsoft Presidio,
    overall and per label type (prompts that contain exactly one in-scope label type).

Study B (unlabelled, real traffic): allenai/WildChat-1M, English first user turns.
    No ground truth. Reports flag and block rates, overlap with Presidio, and
    dumps a seeded sample of flagged prompts for manual audit.

Usage:
    python -m benchmarks.external_eval [--n-a 1500] [--n-b 3000]

Writes benchmarks/external_results.json and audit files that hold row indices, types and a prompt hash
but never prompt text (the prompts belong to strangers and may contain secrets); re-run to read them.
Nothing here is hand-entered.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import logging
import random
import statistics
import time
from collections import Counter, defaultdict
from pathlib import Path

logging.getLogger("pranidhi").setLevel(logging.ERROR)
logging.getLogger("presidio-analyzer").setLevel(logging.ERROR)

from datasets import load_dataset
from presidio_analyzer import AnalyzerEngine
from presidio_analyzer.nlp_engine import NlpEngineProvider

from benchmarks.baseline import ProhibitionOnlyBaseline
from benchmarks.corpus import DEPARTMENTS, PLATFORMS, ROLES
from pranidhi.models import Disposition, UserContext
from pranidhi.pipeline import PranidhiPipeline

OUT = Path(__file__).parent / "external_results.json"
AUDIT = Path(__file__).parent / "external_audit_sample.jsonl"
SENS_AUDIT = Path(__file__).parent / "external_audit_pii_credential_flags.jsonl"
SEED = 20261224

# ai4privacy labels that correspond to what an enterprise DLP control must stop.
IN_SCOPE = {"EMAIL", "SOCIALNUMBER", "TEL", "IP", "PASS", "IDCARD", "PASSPORT", "DRIVERLICENSE"}

# Presidio entities comparable to PRANIDHI's scope (identifier- and credential-like).
PRESIDIO_RESTRICTED = [
    "EMAIL_ADDRESS", "PHONE_NUMBER", "CREDIT_CARD", "IBAN_CODE", "US_SSN", "US_BANK_NUMBER",
    "IP_ADDRESS", "CRYPTO", "US_DRIVER_LICENSE", "US_PASSPORT", "MEDICAL_LICENSE", "UK_NHS",
]

UNKNOWN_CTX = UserContext(user_id="external", role="default", department="unknown", target_platform="unknown")


def make_contexts(n: int, seed: int) -> list[UserContext]:
    """Same role/department/platform mix as the synthetic benchmark, seeded."""
    rng = random.Random(seed)
    return [UserContext(user_id="external", role=rng.choice(ROLES), department=rng.choice(DEPARTMENTS),
                        target_platform=rng.choice(PLATFORMS)) for _ in range(n)]


def make_presidio() -> AnalyzerEngine:
    provider = NlpEngineProvider(nlp_configuration={
        "nlp_engine_name": "spacy",
        "models": [{"lang_code": "en", "model_name": "en_core_web_sm"}],
    })
    return AnalyzerEngine(nlp_engine=provider.create_engine(), supported_languages=["en"])


def presidio_flags(analyzer: AnalyzerEngine, text: str) -> tuple[bool, bool]:
    """Return (restricted-entity block, default-entity block) at score >= 0.5."""
    res = analyzer.analyze(text=text, language="en", score_threshold=0.5)
    default = bool(res)
    restricted = any(r.entity_type in PRESIDIO_RESTRICTED for r in res)
    return restricted, default


def wilson(k: int, n: int, z: float = 1.96) -> list[float]:
    if n == 0:
        return [0.0, 0.0]
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / d
    return [round(max(0.0, c - h), 4), round(min(1.0, c + h), 4)]


def scan_all(prompts: list[str], pipeline, baseline, analyzer, ctxs=None) -> list[dict]:
    rows = []
    ctxs = ctxs or make_contexts(len(prompts), SEED)
    for text, ctx in zip(prompts, ctxs):
        r = pipeline.scan(text, ctx)
        b = baseline.scan(text, ctx)
        pr, pd = presidio_flags(analyzer, text)
        rows.append({
            "pran": r.disposition.value,
            "pran_rewrite": any(x.strategy.value == "SUBSTITUTIVE_REFORMULATION" for x in r.suggestions),
            "pran_types": sorted({a.block.block_type.value for a in r.risk_annotations
                                  if a.disposition != Disposition.GREEN}),
            "base_block": b.disposition == Disposition.RED,
            "pres_restricted": pr,
            "pres_default": pd,
            "pran_ms": r.processing_time_ms,
        })
    return rows


def study_a(n: int, pipeline, baseline, analyzer) -> dict:
    ds = load_dataset("ai4privacy/pii-masking-300k", split="validation")
    ds = ds.filter(lambda r: r["language"] == "English")
    rng = random.Random(SEED)
    idx = list(range(len(ds)))
    rng.shuffle(idx)
    items = []
    for i in idx:
        r = ds[i]
        labels = {m["label"] for m in r["privacy_mask"]} & IN_SCOPE
        if not labels:
            continue
        items.append((r["source_text"], labels))
        if len(items) >= n:
            break
    rows = scan_all([t for t, _ in items], pipeline, baseline, analyzer)

    def rate(pred) -> dict:
        k = sum(1 for r in rows if pred(r))
        return {"flagged": k, "n": len(rows), "recall": round(k / len(rows), 4), "ci95": wilson(k, len(rows))}

    overall = {
        "pranidhi_non_green": rate(lambda r: r["pran"] != "GREEN"),
        "pranidhi_red_block": rate(lambda r: r["pran"] == "RED"),
        "prohibition_only_shared_detector": rate(lambda r: r["base_block"]),
        "presidio_restricted_entities": rate(lambda r: r["pres_restricted"]),
        "presidio_default_entities": rate(lambda r: r["pres_default"]),
    }
    per_label: dict[str, dict] = {}
    for lab in sorted(IN_SCOPE):
        sel = [rw for (t, ls), rw in zip(items, rows) if ls == {lab}]
        if len(sel) < 20:
            continue
        per_label[lab] = {
            "n_prompts_with_only_this_label": len(sel),
            "pranidhi_non_green": round(sum(r["pran"] != "GREEN" for r in sel) / len(sel), 4),
            "presidio_restricted": round(sum(r["pres_restricted"] for r in sel) / len(sel), 4),
            "presidio_default": round(sum(r["pres_default"] for r in sel) / len(sel), 4),
        }
    union = sum(1 for r in rows if (r["pran"] != "GREEN") or r["pres_restricted"])
    return {
        "dataset": "ai4privacy/pii-masking-300k (English validation, prompts with >=1 in-scope label)",
        "in_scope_labels": sorted(IN_SCOPE),
        "n": len(rows),
        "overall": overall,
        "union_pranidhi_or_presidio_restricted": {"flagged": union, "recall": round(union / len(rows), 4)},
        "per_label_single_label_prompts": per_label,
        "caveat": "Prompt-level recall on text written to carry PII; no benign class, so precision is not "
                  "estimated here. Presidio uses en_core_web_sm, score threshold 0.5.",
    }


def study_b(n: int, pipeline, baseline, analyzer) -> dict:
    ds = load_dataset("allenai/WildChat-1M", split="train", streaming=True)
    prompts: list[str] = []
    for r in ds:
        if r.get("language") != "English":
            continue
        conv = r["conversation"]
        if not conv or conv[0].get("role") != "user":
            continue
        text = (conv[0].get("content") or "").strip()
        if 20 <= len(text) <= 4000:
            prompts.append(text)
        if len(prompts) >= n:
            break
    rows = scan_all(prompts, pipeline, baseline, analyzer)
    unk = scan_all(prompts, pipeline, baseline, analyzer, ctxs=[UNKNOWN_CTX] * len(prompts))
    unk_c = Counter(r["pran"] for r in unk)
    N = len(rows)
    c = Counter(r["pran"] for r in rows)
    pran_flag = sum(r["pran"] != "GREEN" for r in rows)
    pres_r = sum(r["pres_restricted"] for r in rows)
    pres_d = sum(r["pres_default"] for r in rows)
    base = sum(r["base_block"] for r in rows)
    both = sum(1 for r in rows if r["pran"] != "GREEN" and r["pres_restricted"])
    coached = sum(1 for r in rows if r["pran"] == "AMBER")
    coached_rw = sum(1 for r in rows if r["pran"] == "AMBER" and r["pran_rewrite"])
    by_type = Counter("+".join(r["pran_types"]) for r in rows if r["pran"] != "GREEN")
    sens_idx = [i for i, r in enumerate(rows)
                if r["pran"] != "GREEN" and ({"PII_FRAGMENT", "CREDENTIAL"} & set(r["pran_types"]))]
    with SENS_AUDIT.open("w", encoding="utf-8") as f:
        for i in sens_idx:
            f.write(json.dumps({"idx": i, "pranidhi": rows[i]["pran"], "types": rows[i]["pran_types"],
                                "prompt_sha256": hashlib.sha256(prompts[i].encode("utf-8")).hexdigest()[:16], "label": None}, ensure_ascii=False) + "\n")
    rng = random.Random(SEED)
    flagged_idx = [i for i, r in enumerate(rows) if r["pran"] != "GREEN" or r["pres_restricted"]]
    sample = rng.sample(flagged_idx, min(120, len(flagged_idx)))
    with AUDIT.open("w", encoding="utf-8") as f:
        for i in sample:
            f.write(json.dumps({"idx": i, "pranidhi": rows[i]["pran"],
                                "presidio_restricted": rows[i]["pres_restricted"],
                                "presidio_default": rows[i]["pres_default"],
                                "prompt_sha256": hashlib.sha256(prompts[i].encode("utf-8")).hexdigest()[:16], "label": None}, ensure_ascii=False) + "\n")
    lat = [r["pran_ms"] for r in rows]
    return {
        "dataset": "allenai/WildChat-1M, English first user turns, 20-4000 chars, first N in stream order",
        "n": N,
        "pranidhi_disposition_pct": {k: round(100 * c[k] / N, 2) for k in ("GREEN", "AMBER", "RED")},
        "prohibition_only_block_pct": round(100 * base / N, 2),
        "presidio_restricted_block_pct": round(100 * pres_r / N, 2),
        "presidio_default_block_pct": round(100 * pres_d / N, 2),
        "pranidhi_flag_pct": round(100 * pran_flag / N, 2),
        "unknown_destination_disposition_pct": {k: round(100 * unk_c[k] / N, 2) for k in ("GREEN", "AMBER", "RED")},
        "flagged_by_both_pranidhi_and_presidio_restricted": both,
        "coached_amber": coached,
        "coached_with_substitutive_rewrite": coached_rw,
        "flagged_by_detected_content_type": dict(by_type.most_common()),
        "pii_or_credential_flagged": len(sens_idx),
        "pii_or_credential_audit_file": SENS_AUDIT.name,
        "pranidhi_mean_latency_ms": round(statistics.mean(lat), 3),
        "audit_sample_file": AUDIT.name,
        "caveat": "No ground truth. Rates describe behaviour on real traffic, not accuracy. "
                  "Flag precision comes from the manual audit of the seeded sample.",
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--n-a", type=int, default=1500)
    ap.add_argument("--n-b", type=int, default=3000)
    ap.add_argument("--legacy-no-gate", action="store_true",
                    help="reproduce release 0.2.0 scoring (no Unrestricted gate); writes external_results_v0.2.0.json")
    a = ap.parse_args()
    global OUT, AUDIT, SENS_AUDIT
    if a.legacy_no_gate:
        from pranidhi.crse import risk_scorer as _rs
        d = list(_rs.RiskScorer.__init__.__defaults__)
        d[-1] = False  # gate_unrestricted is the last keyword
        _rs.RiskScorer.__init__.__defaults__ = tuple(d)
        OUT = OUT.with_name("external_results_v0.2.0.json")
        AUDIT = AUDIT.with_name("_legacy_audit_sample.jsonl")
        SENS_AUDIT = SENS_AUDIT.with_name("_legacy_pii_credential_flags.jsonl")
    pipeline = PranidhiPipeline(policy_path="policies/default.yaml", enable_telemetry=False)
    baseline = ProhibitionOnlyBaseline()
    analyzer = make_presidio()
    t0 = time.time()
    out = {"seed": SEED, "study_a_labelled": study_a(a.n_a, pipeline, baseline, analyzer),
           "study_b_wildchat": study_b(a.n_b, pipeline, baseline, analyzer),
           "runtime_s": round(time.time() - t0, 1)}
    OUT.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
