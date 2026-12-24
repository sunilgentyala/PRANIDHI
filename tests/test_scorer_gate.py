"""Context must raise the risk of sensitive content but never create risk from plain text."""

import itertools

import pytest

from pranidhi.crse.risk_scorer import PLATFORM_RISK, RiskScorer
from pranidhi.idl.decomposer import Decomposer
from pranidhi.models import Disposition, UserContext

PLAIN = [
    "What is probate court?",
    "Stay in Developer Mode",
    "recommend some star wars like movies",
    "How do I reference a nix package when building a nix shell?",
]


def _dispositions(text: str, ctx: UserContext, **kw) -> set[Disposition]:
    scorer = RiskScorer(**kw)
    return {a.disposition for a in scorer.score_blocks(Decomposer().decompose(text), ctx)}


@pytest.mark.parametrize("platform,role", list(itertools.product(PLATFORM_RISK, ["intern", "analyst"])))
def test_plain_text_is_green_under_every_context(platform, role):
    ctx = UserContext(user_id="t", role=role, target_platform=platform)
    for text in PLAIN:
        assert _dispositions(text, ctx) == {Disposition.GREEN}


def test_gate_off_reproduces_v020_over_flagging():
    ctx = UserContext(user_id="t", role="intern", target_platform="unknown")
    assert Disposition.GREEN not in _dispositions("What is probate court?", ctx, gate_unrestricted=False)


def test_sensitive_content_is_still_flagged():
    ctx = UserContext(user_id="t", role="analyst", target_platform="claude")
    got = _dispositions("Email maria.lopez@example.com about the delay", ctx)
    assert Disposition.AMBER in got
