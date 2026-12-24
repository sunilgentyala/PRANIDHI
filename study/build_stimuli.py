"""Run each scenario through the real PRANIDHI pipeline and write study/stimuli.js.

The study page embeds what the engine produced: disposition, the explanation text and
the suggested rewrite. Nothing on screen in the coaching arm is hand-written.
"""
import json, logging, sys
from pathlib import Path
logging.getLogger("pranidhi").setLevel(logging.ERROR)
from pranidhi.models import UserContext
from pranidhi.pipeline import PranidhiPipeline
from study.scenarios import SCENARIOS

p = PranidhiPipeline(policy_path="policies/default.yaml", enable_telemetry=False)
ctx = UserContext(user_id="study", role="analyst", department="operations", target_platform="chatgpt")
out = []
for s in SCENARIOS:
    r = p.scan(s["prompt"], ctx)
    sub = [x for x in r.suggestions if x.strategy.value == "SUBSTITUTIVE_REFORMULATION"]
    red = [x for x in r.suggestions if x.strategy.value == "TOOL_REDIRECTION"]
    out.append({**s, "disposition": r.disposition.value,
                "rationale": (sub or r.suggestions or [None])[0].rationale if r.suggestions else "",
                "rewrite": sub[0].suggested_replacement if sub else "",
                "redirect": red[0].suggested_replacement if red else "",
                "all_suggestions": [{"strategy": x.strategy.value, "text": x.suggested_replacement,
                                     "rationale": x.rationale} for x in r.suggestions]})
    if r.disposition.value == "GREEN":
        sys.exit(f"{s['id']} is GREEN: scenario would show no intervention; fix scenarios.py")
Path("study/stimuli.js").write_text("window.STIMULI = " + json.dumps(out, indent=1, ensure_ascii=False) + ";\n", encoding="utf-8")
print(len(out), "stimuli;", {d: sum(o['disposition']==d for o in out) for d in ('AMBER','RED')})
for o in out[:2]+out[5:6]: print(o["id"], o["disposition"], "|", o["rewrite"][:110], "|", o["rationale"][:140])
