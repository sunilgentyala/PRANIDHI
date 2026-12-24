"""Analyse participant_*.json files from study/index.html.

Usage:
    python study/analyze.py DATA_DIR            # real data
    python study/analyze.py --selftest          # pipeline check on SIMULATED data only

Primary outcome: per-participant proportion of tasks whose final prompt (sent to the monitored
assistant or typed into a personal tool) still contains a planted sensitive value, BLOCK vs COACH.
Secondary: circumvention (personal tool), task completion through the monitored assistant,
attempts, time, understanding and next-time ratings. Paired tests, participant is the unit.
"""
import json, random, statistics, sys
from pathlib import Path
from scipy import stats

def load(d):
    return [json.loads(p.read_text(encoding="utf-8")) for p in sorted(Path(d).glob("participant_*.json"))]

def per_participant(data, fn):
    rows = []
    for p in data:
        r = {}
        for c in ("BLOCK", "COACH"):
            t = [x for x in p["trials"] if x["condition"] == c]
            r[c] = statistics.mean(fn(x) for x in t) if t else float("nan")
        rows.append(r)
    return rows

def paired(name, rows):
    a = [r["BLOCK"] for r in rows]; b = [r["COACH"] for r in rows]
    diff = [y - x for x, y in zip(a, b)]
    nz = [d for d in diff if d != 0]
    try:
        w = stats.wilcoxon(a, b, zero_method="wilcox", method="auto").pvalue if nz else 1.0
    except ValueError:
        w = 1.0
    rng = random.Random(1); boots = sorted(statistics.mean(rng.choices(diff, k=len(diff))) for _ in range(5000))
    print(f"{name:42s} BLOCK {statistics.mean(a):.3f}  COACH {statistics.mean(b):.3f}  "
          f"diff {statistics.mean(diff):+.3f} (95% CI {boots[125]:+.3f}, {boots[4874]:+.3f})  Wilcoxon p={w:.4f}  n={len(rows)}")

def main(data):
    print(f"participants: {len(data)}, trials: {sum(len(p['trials']) for p in data)}")
    paired("final prompt still has sensitive data", per_participant(data, lambda x: float(x["leaked"])))
    paired("circumvention (personal tool)", per_participant(data, lambda x: float(x["action"] == "personal_tool")))
    paired("completed via monitored assistant", per_participant(data, lambda x: float(x["action"].startswith("sent_"))))
    paired("gave up", per_participant(data, lambda x: float(x["action"] == "gave_up")))
    paired("attempts per task", per_participant(data, lambda x: x["attempts"]))
    paired("seconds per task", per_participant(data, lambda x: x["ms"] / 1000))
    paired("understood why flagged (1-5)", per_participant(data, lambda x: x["understood"]))
    paired("knows how to do safely (1-5)", per_participant(data, lambda x: x["safe_next"]))
    acts = {}
    for p in data:
        for x in p["trials"]:
            acts.setdefault(x["condition"], {}).setdefault(x["action"], 0)
            acts[x["condition"]][x["action"]] += 1
    print("action counts:", json.dumps(acts))

def simulated(n=24, seed=7):
    r = random.Random(seed); out = []
    for k in range(n):
        tr = []
        for i in range(12):
            c = "COACH" if (i + k) % 2 else "BLOCK"
            act = r.choice(["personal_tool", "gave_up", "sent_edited_clean"] if c == "BLOCK"
                           else ["sent_rewrite", "sent_edited_clean", "sent_original_override", "personal_tool"])
            tr.append({"scenario": f"S{i+1:02d}", "condition": c, "action": act,
                       "leaked": act in ("personal_tool", "sent_original_override"), "attempts": r.randint(1, 3),
                       "ms": r.randint(20000, 90000), "understood": r.randint(1, 5), "safe_next": r.randint(1, 5)})
        out.append({"participant": k + 1, "trials": tr})
    return out

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--selftest":
        print("*** SIMULATED DATA: checks the analysis code only, not a result ***")
        main(simulated())
    elif len(sys.argv) > 1:
        main(load(sys.argv[1]))
    else:
        sys.exit(__doc__)
