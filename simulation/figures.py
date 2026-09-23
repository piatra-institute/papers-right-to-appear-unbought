"""Figures for *The Right to Appear Unbought*. Each reads the results dict and
writes one PNG. No new computation; every plotted value is a results key.
"""
from __future__ import annotations

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def plot_filter(results: dict, path: str) -> None:
    f = results["purity_as_filter"]
    norms = [r["purity_norm"] for r in f["norm_sweep"]]
    grad = [r["class_gradient_expected"] for r in f["norm_sweep"]]
    surv_p = [r["survivor_purity_expected"] for r in f["norm_sweep"]]
    ent_p = [r["entrant_purity"] for r in f["norm_sweep"]]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.5, 3.8))
    ax1.plot(norms, grad, "o-", color="#b2182b", ms=3)
    ax1.set_xlabel("field purity norm")
    ax1.set_ylabel("class gradient (privileged / working survival)")
    ax1.set_title("Class survival ratio against purity norm", fontsize=10)
    ax2.plot(norms, surv_p, "-", color="#2166ac", label="survivors")
    ax2.plot(norms, ent_p, "--", color="#888", label="entrants")
    ax2.set_xlabel("field purity norm")
    ax2.set_ylabel("average purity posture")
    ax2.set_title("Mean purity of entrants and survivors", fontsize=10)
    ax2.legend(fontsize=8)
    fig.tight_layout(); fig.savefig(path, dpi=150); plt.close(fig)


def plot_invisibility(results: dict, path: str) -> None:
    b = results["baseline"]
    fig, ax = plt.subplots(figsize=(6.6, 4))
    bars = {
        "corr(attention,\ncultural value)": b["corr_attention_cultural_value"],
        "corr(purity,\ntalent)": b["corr_purity_talent"],
        "corr(purity,\nwealth)": b["corr_purity_wealth"],
    }
    ax.bar(list(bars.keys()), list(bars.values()),
           color=["#777", "#1a9850", "#b2182b"])
    ax.axhline(0, color="#000", lw=0.6)
    ax.set_ylabel("correlation")
    ax.set_ylim(-0.1, 1.0)
    ax.set_title("Correlations at entry (baseline field)")
    for i, v in enumerate(bars.values()):
        ax.text(i, v + 0.02, f"{v:.2f}", ha="center", fontsize=9)
    fig.tight_layout(); fig.savefig(path, dpi=150); plt.close(fig)


def plot_policy(results: dict, path: str) -> None:
    p = results["policy"]
    order = ["baseline", "minimum_fee", "public_funding", "housing_support"]
    gaps = [p["outcomes"][k]["class_survival_gap_expected"] for k in order]
    kept = [p["outcomes"][k]["scene_value_kept_expected"] for k in order]
    labels = [k.replace("_", "\n") for k in order]
    x = range(len(order))
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar([i - 0.2 for i in x], gaps, width=0.4, color="#b2182b",
           label="class survival gap (top minus bottom third)")
    ax.bar([i + 0.2 for i in x], kept, width=0.4, color="#1a9850",
           label="scene value kept")
    ax.set_xticks(list(x))
    ax.set_xticklabels(["baseline", "minimum fee\n(0.6)", "income floor\n(0.5 / month)",
                        "one-off buffer\n(18 months)"], fontsize=8)
    ax.set_ylim(0, 0.65)
    ax.set_ylabel("share")
    ax.set_title("Class survival gap and scene value kept under each policy (expected)")
    ax.legend(fontsize=8, loc="upper center", ncol=2)
    fig.tight_layout(); fig.savefig(path, dpi=150); plt.close(fig)
