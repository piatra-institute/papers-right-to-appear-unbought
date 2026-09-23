"""Agent-based model for *The Right to Appear Unbought*: the Purity / Scene Machine.

Every number cited in the paper's modelled sections is a key in the dict this
module returns. The population is drawn under a fixed seed (SEED), so the run is
reproducible to the last digit.

The model. A cultural field holds N artists. Each has a parental-wealth
percentile w, from which two insulations follow: a financial buffer B (months of
survival the artist can absorb without art income) and an inherited attention
prior A. Talent and the propensity to produce scene value (curation, archiving,
organizing) are drawn INDEPENDENTLY of wealth: the model never assumes the rich
are more gifted or more devoted. Each artist chooses a public purity posture
p in [0,1], higher meaning more anti-commercial, and purity costs money because
it forgoes monetization. Wealth lowers the cost of purity, so high-buffer
artists optimally choose higher p. The field then runs as a survival filter over
a horizon: an artist exits if its buffer is exhausted by the shortfall its purity
posture creates, and a visibly commercial artist in a high-purity-norm field can
also be excluded by gatekeepers. Both filters fall hardest on low-buffer artists.

The point of the model is that observed "luxury purity" need not be insincerity.
It is a survivorship artifact: the field looks pure because the poor-and-devoted
were filtered out, leaving the buffered-and-pure, even when purity is uncorrelated
with talent or scene value at entry.

Magnitudes are illustrative and anchored to public figures (the British ~4x
class-origin gradient into creative work; UK musician and visual-artist income
surveys; reported unpaid-work rates). They are not estimates for any named scene.
"""
from __future__ import annotations

import numpy as np

SEED = 71540
N = 4000
T = 120                # horizon in months (10 years)

# --- field parameters (the playground sliders) -----------------------------
RENT = 1.0             # monthly survival cost, normalized
MARKET = 2.0           # scale of commercial income available in the field
ATT_GAIN = 1.5         # convexity of attention -> income (platform concentration)
PURITY_NORM = 0.7      # how strongly the field rewards anti-commerciality (0..1)
GATEKEEPER = 0.012     # monthly exclusion hazard for the visibly commercial
SUB_SCALE = 1.3        # scale of recurring hidden subsidy for the wealthy
FUNDING = 0.0          # public income floor, independent of purity (policy)
MIN_FEE = 0.0          # minimum fee per paid engagement (policy)
HOUSING = 0.0          # buffer top-up for low-wealth artists, months (policy)

# purity-choice weights: wealth raises chosen purity, need lowers it, and an
# intrinsic disposition (drawn per agent) keeps purity from being a deterministic
# function of wealth -- the same observed posture has several causal sources.
P0 = 0.40
KAPPA_B = 0.16         # buffer -> purity
KAPPA_S = 0.22         # field norm -> purity
KAPPA_N = 0.22         # need (dependence) -> commercial


def make_population(seed: int = SEED, n: int = N) -> dict:
    rng = np.random.default_rng(seed)
    w = rng.uniform(0.0, 1.0, n)                       # parental-wealth percentile
    # buffer in months: lognormal mapped from the wealth percentile, heavy right
    # skew. Bottom decile a fraction of a month, median ~4, top decile a few years.
    z = (w - 0.5) / 0.18                               # percentile -> z-ish
    buffer = np.exp(1.4 + 1.0 * z)                     # months of runway
    buffer = np.clip(buffer, 0.2, 400.0)
    # inherited attention: small for most, a boost concentrated at the top
    att = rng.beta(1.2, 18.0, n) + np.where(w > 0.85, (w - 0.85) * 1.6, 0.0)
    # talent, scene-value propensity, archival value: INDEPENDENT of wealth
    talent = rng.beta(2.0, 2.0, n)
    scene = rng.beta(2.0, 5.0, n)                      # most low, a few high
    archival = 0.5 * scene + 0.5 * rng.beta(2.0, 6.0, n)
    # network is scene-based, not attention-based, so cultural value is not just
    # attention wearing other names
    network = 0.7 * scene + 0.3 * rng.beta(2.0, 6.0, n)
    comm = rng.beta(2.0, 2.0, n)                       # commercial skill, independent
    need = rng.uniform(0.3, 1.0, n)                    # dependence on art income
    intrinsic = rng.normal(0.0, 0.22, n)               # intrinsic purity disposition
    # hidden subsidy: recurring support (inherited housing, family transfers,
    # elite-network day jobs) that rises steeply with parental wealth and lets
    # purity be sustained rather than merely cushioned
    subsidy = SUB_SCALE * np.clip((w - 0.3) / 0.7, 0.0, 1.0) ** 1.5
    return dict(w=w, buffer=buffer, att=att, talent=talent, scene=scene,
                archival=archival, network=network, comm=comm, need=need,
                intrinsic=intrinsic, subsidy=subsidy, rng=rng)


def wealth_tercile(w: np.ndarray) -> np.ndarray:
    """0 = working (bottom third), 1 = middle, 2 = privileged (top third)."""
    q1, q2 = np.quantile(w, [1 / 3, 2 / 3])
    return np.where(w <= q1, 0, np.where(w <= q2, 1, 2))


def chosen_purity(pop: dict, norm: float = PURITY_NORM) -> np.ndarray:
    zlogB = (np.log(pop["buffer"]) - np.log(pop["buffer"]).mean()) / np.log(pop["buffer"]).std()
    p = (P0 + KAPPA_B * zlogB + KAPPA_S * norm
         - KAPPA_N * pop["need"] + pop["intrinsic"])
    return np.clip(p, 0.0, 1.0)


def cultural_value(pop: dict) -> np.ndarray:
    """Total cultural value, dominated by scene and archival contribution; mass
    attention is only a small part, so platform reach is a weak proxy for it."""
    att_capped = np.minimum(pop["att"] / (pop["att"].mean() + 1e-9), 3.0)
    return (0.05 * att_capped
            + 0.50 * pop["scene"]
            + 0.20 * pop["network"]
            + 0.25 * pop["archival"])


def _run_field(pop: dict, norm: float = PURITY_NORM, rent: float = RENT,
               funding: float = FUNDING, min_fee: float = MIN_FEE,
               housing: float = HOUSING, gatekeeper: float = GATEKEEPER,
               horizon: int = T) -> dict:
    """Run the survival filter once; return per-agent survival and the posture."""
    p = chosen_purity(pop, norm)
    buffer = pop["buffer"].copy()
    if housing > 0:                                    # buffer support for low wealth
        buffer = buffer + housing * (pop["w"] < 1 / 3)
    # monthly art income: purity forgoes commercial income; attention multiplies it
    att_mult = 1.0 + ATT_GAIN * pop["att"]
    income = MARKET * pop["comm"] * (1.0 - p) * att_mult + min_fee * (1.0 - p)
    # recurring hidden subsidy lets the wealthy sustain a purity posture; public
    # funding is the same kind of floor offered to everyone
    net = income + funding + pop["subsidy"] - rent
    buffer_cash = buffer * rent
    # economic survival: positive cash flow, or buffer outlasts the shortfall
    shortfall = np.maximum(rent - income - funding - pop["subsidy"], 1e-9)
    months_survivable = np.where(net >= 0, np.inf, buffer_cash / shortfall)
    econ_survive = months_survivable >= horizon
    # gatekeeper exclusion: the visibly commercial in a high-norm field
    hazard = gatekeeper * norm * (1.0 - p)
    p_excluded = 1.0 - np.exp(-hazard * horizon)
    excluded = pop["rng"].random(len(p)) < p_excluded
    survive = econ_survive & (~excluded)
    # expected survival probability per agent (the exclusion draw integrated
    # out): removes the Monte Carlo noise of the gatekeeper lottery
    p_survive = econ_survive * (1.0 - p_excluded)
    return {"p": p, "survive": survive, "econ_survive": econ_survive,
            "p_survive": p_survive,
            "excluded": excluded, "months_survivable": months_survivable}


# ---------------------------------------------------------------------------
# Study A: the baseline ecosystem. Reproduce the class gradient as output,
# measure the survivorship purity inflation, the attention/value gap, and the
# scene value lost to dropout.
# ---------------------------------------------------------------------------
def baseline() -> dict:
    pop = make_population()
    ter = wealth_tercile(pop["w"])
    res = _run_field(pop)
    surv = res["survive"]
    cv = cultural_value(pop)

    s_work = float(surv[ter == 0].mean())
    s_mid = float(surv[ter == 1].mean())
    s_priv = float(surv[ter == 2].mean())
    class_gradient = float(s_priv / s_work) if s_work > 0 else float("inf")
    class_survival_gap = float(s_priv - s_work)

    # survivorship purity inflation: the field looks more pure than its entrants
    p_entrants = float(res["p"].mean())
    p_survivors = float(res["p"][surv].mean())
    # is purity correlated with talent or scene value at entry? (should be ~0)
    corr_p_talent = float(np.corrcoef(res["p"], pop["talent"])[0, 1])
    corr_p_scene = float(np.corrcoef(res["p"], pop["scene"])[0, 1])
    corr_p_wealth = float(np.corrcoef(res["p"], pop["w"])[0, 1])

    # luxury purity index: purity of high-buffer minus low-buffer
    hi = pop["buffer"] >= np.quantile(pop["buffer"], 2 / 3)
    lo = pop["buffer"] <= np.quantile(pop["buffer"], 1 / 3)
    luxury_purity_index = float(res["p"][hi].mean() - res["p"][lo].mean())

    # platform-invisibility gap: attention is a weak proxy for cultural value
    att_norm = pop["att"] / (pop["att"].mean() + 1e-9)
    corr_att_cv = float(np.corrcoef(att_norm, cv)[0, 1])
    # the scene-central invisibles: high cultural value, low attention
    central = cv >= np.quantile(cv, 0.8)
    invisible = pop["att"] <= np.quantile(pop["att"], 0.5)
    scene_invisible = central & invisible
    frac_scene_invisible = float(scene_invisible.mean())
    # of those, what share are filtered out (the field starves its stewards)
    invisible_dropout = float((~surv)[scene_invisible].mean())

    # scene value lost through dropout
    total_scene = float((pop["scene"] + pop["archival"]).sum())
    lost_scene = float((pop["scene"] + pop["archival"])[~surv].sum())
    scene_value_lost_frac = lost_scene / total_scene

    ps = res["p_survive"]
    e_work = float(ps[ter == 0].mean())
    e_priv = float(ps[ter == 2].mean())
    e_scene_lost = float(((pop["scene"] + pop["archival"]) * (1 - ps)).sum()) / total_scene
    e_p_surv = float((res["p"] * ps).sum() / ps.sum())
    e_inv_drop = float((1 - ps)[scene_invisible].mean())
    return {
        "survival_working_expected": e_work,
        "survival_privileged_expected": e_priv,
        "class_gradient_expected": e_priv / e_work,
        "class_survival_gap_expected": e_priv - e_work,
        "purity_survivors_expected": e_p_surv,
        "scene_value_lost_fraction_expected": e_scene_lost,
        "invisible_steward_dropout_rate_expected": e_inv_drop,
        "n": N, "horizon_months": T,
        "survival_working": s_work, "survival_middle": s_mid,
        "survival_privileged": s_priv,
        "class_gradient_priv_over_work": class_gradient,
        "class_survival_gap": class_survival_gap,
        "purity_entrants": p_entrants, "purity_survivors": p_survivors,
        "survivorship_purity_inflation": p_survivors - p_entrants,
        "corr_purity_talent": corr_p_talent,
        "corr_purity_scene": corr_p_scene,
        "corr_purity_wealth": corr_p_wealth,
        "luxury_purity_index": luxury_purity_index,
        "corr_attention_cultural_value": corr_att_cv,
        "frac_scene_central_but_invisible": frac_scene_invisible,
        "invisible_steward_dropout_rate": invisible_dropout,
        "scene_value_lost_fraction": scene_value_lost_frac,
        "overall_survival": float(surv.mean()),
    }


# ---------------------------------------------------------------------------
# Study B: the purity norm is a class filter. Sweep how strongly the field
# rewards anti-commerciality and watch the class gradient and the survivorship
# purity inflation rise together. Also sweep rent.
# ---------------------------------------------------------------------------
def purity_as_filter() -> dict:
    pop = make_population()
    ter = wealth_tercile(pop["w"])
    norms = np.linspace(0.0, 1.0, 21)
    norm_sweep = []
    for nm in norms:
        res = _run_field(pop, norm=float(nm))
        surv = res["survive"]
        sw = surv[ter == 0].mean()
        sp = surv[ter == 2].mean()
        norm_sweep.append({
            "purity_norm": float(nm),
            "class_gradient": float(sp / sw) if sw > 0 else None,
            "class_survival_gap": float(sp - sw),
            "survivor_purity": float(res["p"][surv].mean()) if surv.any() else None,
            "entrant_purity": float(res["p"].mean()),
            "class_gradient_expected": float(res["p_survive"][ter == 2].mean()
                                             / res["p_survive"][ter == 0].mean()),
            "survivor_purity_expected": float((res["p"] * res["p_survive"]).sum()
                                              / res["p_survive"].sum()),
        })
    rents = np.linspace(0.6, 1.6, 21)
    rent_sweep = []
    for rt in rents:
        res = _run_field(pop, rent=float(rt))
        surv = res["survive"]
        sw = surv[ter == 0].mean()
        sp = surv[ter == 2].mean()
        rent_sweep.append({
            "rent": float(rt),
            "class_gradient": float(sp / sw) if sw > 0 else None,
            "working_survival": float(sw),
        })
    # the gradient at no-norm vs full-norm
    g_lo = norm_sweep[0]["class_gradient"]
    g_hi = norm_sweep[-1]["class_gradient"]
    ge_lo = norm_sweep[0]["class_gradient_expected"]
    ge_hi = norm_sweep[-1]["class_gradient_expected"]
    return {
        "gradient_at_zero_norm_expected": ge_lo,
        "gradient_at_full_norm_expected": ge_hi,
        "gradient_amplification_expected": ge_hi / ge_lo,
        "gradient_expected_monotone_in_norm": bool(all(
            norm_sweep[i + 1]["class_gradient_expected"] >= norm_sweep[i]["class_gradient_expected"] - 1e-12
            for i in range(len(norm_sweep) - 1))),
        "norm_sweep": norm_sweep,
        "rent_sweep": rent_sweep,
        "gradient_at_zero_norm": g_lo,
        "gradient_at_full_norm": g_hi,
        "gradient_amplification": (g_hi / g_lo) if (g_lo and g_hi) else None,
    }


# ---------------------------------------------------------------------------
# Study C: policy. Compare interventions on the class survival gap and the
# scene value preserved: a public income floor, a minimum fee, and housing /
# buffer support targeted at low-wealth artists.
# ---------------------------------------------------------------------------
def _policy_outcome(pop: dict, **kw) -> dict:
    ter = wealth_tercile(pop["w"])
    res = _run_field(pop, **kw)
    surv = res["survive"]
    sw = float(surv[ter == 0].mean())
    sp = float(surv[ter == 2].mean())
    total_scene = float((pop["scene"] + pop["archival"]).sum())
    kept_scene = float((pop["scene"] + pop["archival"])[surv].sum()) / total_scene
    ps = res["p_survive"]
    esw = float(ps[ter == 0].mean())
    esp = float(ps[ter == 2].mean())
    ekept = float(((pop["scene"] + pop["archival"]) * ps).sum()) / total_scene
    return {"class_survival_gap_expected": esp - esw, "working_survival_expected": esw,
            "scene_value_kept_expected": ekept,
            "class_survival_gap": sp - sw, "working_survival": sw,
            "privileged_survival": sp, "scene_value_kept": kept_scene,
            "overall_survival": float(surv.mean())}


def policy() -> dict:
    pop = make_population()
    base = _policy_outcome(pop)
    funding = _policy_outcome(pop, funding=0.5)
    min_fee = _policy_outcome(pop, min_fee=0.6)
    housing = _policy_outcome(pop, housing=18.0)        # 18 months buffer for low wealth
    # rank by gap reduction
    rows = {"baseline": base, "public_funding": funding,
            "minimum_fee": min_fee, "housing_support": housing}
    reductions = {k: base["class_survival_gap"] - v["class_survival_gap"]
                  for k, v in rows.items() if k != "baseline"}
    best = max(reductions, key=reductions.get)
    return {
        "outcomes": rows,
        "gap_reduction_vs_baseline": reductions,
        "best_lever_for_class_gap": best,
        "baseline_gap": base["class_survival_gap"],
        "baseline_scene_kept": base["scene_value_kept"],
    }


# ---------------------------------------------------------------------------
def run() -> dict:
    return {
        "params": {
            "n": N, "horizon_months": T, "rent": RENT, "market": MARKET,
            "att_gain": ATT_GAIN, "purity_norm": PURITY_NORM,
            "gatekeeper": GATEKEEPER, "seed": SEED,
            "p0": P0, "kappa_buffer": KAPPA_B, "kappa_norm": KAPPA_S,
            "kappa_need": KAPPA_N,
        },
        "baseline": baseline(),
        "purity_as_filter": purity_as_filter(),
        "policy": policy(),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=2)[:3000])
