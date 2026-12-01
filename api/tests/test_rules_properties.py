"""Property-based tests for the ScamShield rule engine.

Run: python -m pytest -q api/tests
Requires: pytest, hypothesis (see api/requirements-dev.txt)
"""

from __future__ import annotations

import sys
from pathlib import Path

from hypothesis import given, settings, strategies as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from main import AnalyzeRequest, analyze  # noqa: E402


def run(text: str):
    return analyze(AnalyzeRequest(text=text or " "))


@settings(max_examples=200, deadline=None)
@given(st.text(max_size=400))
def test_score_is_bounded(text: str) -> None:
    result = run(text)
    assert 0 <= result.score <= 100


@settings(max_examples=200, deadline=None)
@given(st.text(max_size=400))
def test_level_matches_thresholds(text: str) -> None:
    result = run(text)
    if result.score >= 55:
        assert result.level == "high"
    elif result.score >= 25:
        assert result.level == "medium"
    else:
        assert result.level == "low"


@settings(max_examples=200, deadline=None)
@given(st.text(max_size=400))
def test_high_risk_always_has_actions(text: str) -> None:
    result = run(text)
    if result.level == "high":
        assert result.patterns, "high risk must name at least one pattern"
        assert all(p.actions for p in result.patterns), "every pattern needs an action"


@settings(max_examples=200, deadline=None)
@given(st.text(max_size=400))
def test_evidence_is_a_real_substring(text: str) -> None:
    result = run(text)
    lowered = text.lower()
    for pattern in result.patterns:
        for item in pattern.evidence:
            assert item.lower() in lowered, f"evidence not found in input: {item!r}"


@settings(max_examples=200, deadline=None)
@given(st.text(max_size=300))
def test_urgency_never_lowers_the_score(text: str) -> None:
    base = run(text)
    with_urgency = run(text + " URGENT: act immediately")
    assert with_urgency.score >= base.score
