"""Small functions shared by the notebooks."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import chi2

DATA = Path(__file__).resolve().parents[1] / "data"
BLUE, INK, GREY, GRID = "#257de0", "#191919", "#666666", "#e7e7e7"
FULL_CREDIBILITY = 1082  # claims needed for a rate to be within 5% of the truth, 90% of the time


def segment_table(policies, by):
    """Claims experience for each group in `by`.

    Everything is measured against time insured (exposure), because a policy
    held for a month has had less chance to claim than one held for a year.
    """
    t = policies.groupby(by, observed=True).agg(
        policies=("IDpol", "size"),
        years_insured=("Exposure", "sum"),
        claims=("ClaimNb", "sum"),
        cost=("cost", "sum"),
        capped_cost=("capped_cost", "sum"),
    )
    t["claims_per_100_years"] = 100 * t["claims"] / t["years_insured"]
    # 95% range for the claim rate, treating claim counts as Poisson
    t["low"] = 100 * chi2.ppf(0.025, 2 * t["claims"]) / 2 / t["years_insured"]
    t["high"] = 100 * chi2.ppf(0.975, 2 * (t["claims"] + 1)) / 2 / t["years_insured"]
    t["average_claim"] = t["capped_cost"] / t["claims"]
    t["cost_per_year"] = t["capped_cost"] / t["years_insured"]
    t["raw_cost_per_year"] = t["cost"] / t["years_insured"]
    t["credibility"] = np.minimum(1, np.sqrt(t["claims"] / FULL_CREDIBILITY))
    return t


def show(table, columns=None):
    """Format a segment table for reading."""
    formats = {
        "policies": "{:,.0f}", "years_insured": "{:,.0f}", "claims": "{:,.0f}", "claims_per_100_years": "{:.1f}",
        "low": "{:.1f}", "high": "{:.1f}", "average_claim": "€{:,.0f}", "cost_per_year": "€{:,.0f}",
        "raw_cost_per_year": "€{:,.0f}", "credibility": "{:.0%}",
    }
    columns = columns or ["policies", "years_insured", "claims", "claims_per_100_years", "average_claim", "cost_per_year", "credibility"]
    table = table[columns]
    return table.style.format({c: formats[c] for c in columns if c in formats})


def rate_chart(table, title, average, value="claims_per_100_years", low="low", high="high", xlabel="Claims per 100 years insured", ax=None):
    """Dots with 95% ranges, and a dashed line at the average."""
    if ax is None:
        _, ax = plt.subplots(figsize=(8, 0.32 * len(table) + 1.3))
    y = np.arange(len(table))[::-1]
    ax.hlines(y, table[low], table[high], color=BLUE, linewidth=2, alpha=0.45)
    ax.plot(table[value], y, "o", color=BLUE, markersize=8)
    ax.axvline(average, color=GREY, linestyle="--", linewidth=1)
    ax.annotate("average", (average, 1), xycoords=("data", "axes fraction"), xytext=(4, 2), textcoords="offset points", color=GREY, fontsize=9)
    ax.set_yticks(y, table.index)
    ax.set_ylim(-0.6, len(table) - 0.4)
    ax.set_title(title, loc="left", color=INK, fontsize=12, pad=16)
    ax.set_xlabel(xlabel, color=GREY)
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, colors=GREY)
    plt.tight_layout()
    return ax
