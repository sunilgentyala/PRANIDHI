"""
What does the suggested rewrite actually remove from a coached (AMBER) prompt?

Ground truth is the set of values the corpus generator planted in each prompt,
independent of the detector. Utility is the share of the other (non-planted)
words that survive the rewrite. No human judgement is involved.
"""

from __future__ import annotations

import collections
import json
import re
from pathlib import Path

from benchmarks import corpus as C
from pranidhi import PranidhiPipeline

_PATTERNS = {
    "email": r"[a-z.]+@example\.com",
    "ssn": r"\d{3}-\d{2}-\d{4}",
    "account": r"#\d{4}-\d{4}",
    "percentage": r"\d+\.\d%",
}


def planted(text: str) -> list[tuple[str, str]]:
    values = [("name", n) for n in C.FAKE_NAMES if n in text]
    values += [("company", c) for c in C.FAKE_COMPANIES if c in text]
    for kind, pattern in _PATTERNS.items():
        values += [(kind, m) for m in re.findall(pattern, text)]
    return values


def evaluate() -> dict:
    pipeline = PranidhiPipeline(policy_path="policies/default.yaml", enable_telemetry=False)
    outcomes: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    removed: collections.Counter = collections.Counter()
    total: collections.Counter = collections.Counter()
    retained_words: list[float] = []

    for item in C.generate_corpus():
        result = pipeline.scan(item.prompt, {
            "role": item.role, "department": item.department,
            "target_platform": item.target_platform,
        })
        if result.disposition.value != "AMBER":
            continue
        counts = outcomes[item.category]
        counts["coached"] += 1
        rewrite = next((
            s.suggested_replacement for s in result.suggestions
            if s.strategy.value == "SUBSTITUTIVE_REFORMULATION"
        ), None)
        if rewrite is None:
            counts["advice_only"] += 1
            continue
        counts["rewrite"] += 1
        values = planted(item.prompt)
        for kind, value in values:
            total[kind] += 1
            removed[kind] += value not in rewrite
        if values and not any(v in rewrite for _, v in values):
            counts["all_planted_values_removed"] += 1
        rest = item.prompt
        for _, value in values:
            rest = rest.replace(value, " ")
        words = re.findall(r"[A-Za-z]{2,}", rest)
        if words:
            kept = collections.Counter(re.findall(r"[A-Za-z]{2,}", rewrite))
            retained_words.append(
                sum((collections.Counter(words) & kept).values()) / len(words)
            )

    return {
        "by_category": {k: dict(v) for k, v in sorted(outcomes.items())},
        "planted_values_in_rewritten_prompts": {
            k: {"total": total[k], "removed": removed[k]} for k in sorted(total)
        },
        "mean_share_of_other_words_retained": round(
            sum(retained_words) / len(retained_words), 4
        ) if retained_words else None,
    }


if __name__ == "__main__":
    report = evaluate()
    Path(__file__).with_name("rewrite_results.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(report, indent=2))
