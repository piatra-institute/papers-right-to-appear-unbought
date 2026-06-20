"""Orchestrator: reproduces every modelled number in the paper.

    cd simulation
    uv run run_all.py

Writes output/results.json and output/figures/. The population is seeded
(analyses.SEED), so the run is reproducible to the last digit.
"""
from __future__ import annotations

import json
from pathlib import Path

from analyses import run
from figures import plot_filter, plot_invisibility, plot_policy

OUT = Path(__file__).parent / "output"


def main() -> None:
    (OUT / "figures").mkdir(parents=True, exist_ok=True)
    results = run()
    (OUT / "results.json").write_text(json.dumps(results, indent=2))
    plot_filter(results, str(OUT / "figures" / "filter.png"))
    plot_invisibility(results, str(OUT / "figures" / "invisibility.png"))
    plot_policy(results, str(OUT / "figures" / "policy.png"))

    b, f, p = results["baseline"], results["purity_as_filter"], results["policy"]
    print("BASELINE")
    print(f"  survival work/mid/priv : {b['survival_working']:.3f} / "
          f"{b['survival_middle']:.3f} / {b['survival_privileged']:.3f}")
    print(f"  class gradient         : {b['class_gradient_priv_over_work']:.2f}x  "
          f"(gap {b['class_survival_gap']:.3f})")
    print(f"  purity entrants->surv  : {b['purity_entrants']:.3f} -> "
          f"{b['purity_survivors']:.3f}  (inflation {b['survivorship_purity_inflation']:.3f})")
    print(f"  corr purity~talent     : {b['corr_purity_talent']:.3f}")
    print(f"  corr purity~wealth     : {b['corr_purity_wealth']:.3f}")
    print(f"  luxury purity index    : {b['luxury_purity_index']:.3f}")
    print(f"  corr attention~value   : {b['corr_attention_cultural_value']:.3f}")
    print(f"  steward dropout rate   : {b['invisible_steward_dropout_rate']:.3f}")
    print(f"  scene value lost       : {b['scene_value_lost_fraction']:.3f}")
    print("PURITY AS FILTER")
    print(f"  gradient 0-norm        : {f['gradient_at_zero_norm']:.2f}x")
    print(f"  gradient full-norm     : {f['gradient_at_full_norm']:.2f}x")
    print(f"  amplification          : {f['gradient_amplification']:.2f}x")
    print("POLICY (gap reduction vs baseline)")
    for k, v in p["gap_reduction_vs_baseline"].items():
        print(f"  {k:16s}: {v:+.3f}")
    print(f"  best lever             : {p['best_lever_for_class_gap']}")


if __name__ == "__main__":
    main()
