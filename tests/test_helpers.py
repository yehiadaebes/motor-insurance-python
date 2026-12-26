"""Check the calculations on a tiny example that can be worked out by hand."""
import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "notebooks"))
from helpers import segment_table

POLICIES = pd.DataFrame({
    "IDpol": ["1", "2", "3", "4"],
    "group": ["A", "A", "B", "B"],
    "Exposure": [0.5, 1.5, 1.0, 1.0],
    "ClaimNb": [1, 0, 0, 0],
    "cost": [60_000.0, 0, 0, 0],
    "capped_cost": [50_000.0, 0, 0, 0],
})


def test_rate_uses_time_insured_not_number_of_policies():
    # Group A: 1 claim over 2 years insured = 50 per 100 years
    assert segment_table(POLICIES, "group").loc["A", "claims_per_100_years"] == 50


def test_cost_per_year_equals_rate_times_average_claim():
    a = segment_table(POLICIES, "group").loc["A"]
    assert a["cost_per_year"] == pytest.approx(a["claims_per_100_years"] / 100 * a["average_claim"])
    assert a["cost_per_year"] == 25_000


def test_cap_only_changes_the_capped_figures():
    assert segment_table(POLICIES, "group").loc["A", "raw_cost_per_year"] == 30_000


def test_range_contains_the_rate():
    a = segment_table(POLICIES, "group").loc["A"]
    assert a["low"] < a["claims_per_100_years"] < a["high"]


def test_credibility_is_full_at_1082_claims():
    big = POLICIES.assign(ClaimNb=[1082, 0, 0, 0])
    assert segment_table(big, "group").loc["A", "credibility"] == 1
