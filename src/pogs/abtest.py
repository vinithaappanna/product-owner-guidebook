"""A/B test basics: a two-proportion z-test and a simulation of the peeking error.

The z-test uses the normal approximation and assumes the sample size was fixed before
looking [S27]. `peeking_false_positive_rate` runs A/A tests (both arms identical) and stops
at the first look that reaches p < alpha, to show how often a team would "find" a winner
that does not exist. All simulation is seeded and deterministic. Teaching code, not a
replacement for a proper experimentation platform.
"""
import math
import random
from statistics import NormalDist


def two_proportion_z(conv_a: int, n_a: int, conv_b: int, n_b: int) -> dict:
    """Pooled two-proportion z-test, two-sided. Returns rates, difference (b minus a), z and p.
    Raises ValueError for empty arms or conversions outside 0..n."""
    if n_a <= 0 or n_b <= 0:
        raise ValueError("each arm needs at least one observation")
    if not (0 <= conv_a <= n_a and 0 <= conv_b <= n_b):
        raise ValueError("conversions must be between 0 and the arm size")
    pa, pb = conv_a / n_a, conv_b / n_b
    pooled = (conv_a + conv_b) / (n_a + n_b)
    se = math.sqrt(pooled * (1 - pooled) * (1 / n_a + 1 / n_b))
    if se == 0:
        return {"rate_a": pa, "rate_b": pb, "diff": pb - pa, "z": 0.0, "p_value": 1.0}
    z = (pb - pa) / se
    p = math.erfc(abs(z) / math.sqrt(2))          # two-sided normal tail
    return {"rate_a": round(pa, 4), "rate_b": round(pb, 4), "diff": round(pb - pa, 4),
            "z": round(z, 3), "p_value": round(p, 4)}


def peeking_false_positive_rate(n_per_arm: int = 1000, looks: int = 10, base_rate: float = 0.3,
                                alpha: float = 0.05, sims: int = 400, seed: int = 11) -> dict:
    """A/A simulation. Each run gets `looks` equally spaced analyses. Returns the share of runs
    with p < alpha at the FINAL look only (the fixed-sample plan) and the share with p < alpha
    at ANY look (stop at the first significant one). Both arms share `base_rate`, so every
    'significant' result is a false positive. Monte Carlo error is about 1 to 2 points at the
    default size, so read the gap, not the decimals."""
    if looks < 1 or n_per_arm < looks:
        raise ValueError("need at least one look and at least one observation per look")
    rng = random.Random(seed)
    step = n_per_arm // looks
    final_hits = any_hits = 0
    for _ in range(sims):
        ca = cb = 0
        hit_any = hit_final = False
        for k in range(1, looks + 1):
            ca += sum(rng.random() < base_rate for _ in range(step))
            cb += sum(rng.random() < base_rate for _ in range(step))
            p = two_proportion_z(ca, k * step, cb, k * step)["p_value"]
            if p < alpha:
                hit_any = True
                if k == looks:
                    hit_final = True
        final_hits += hit_final
        any_hits += hit_any
    return {"sims": sims, "looks": looks, "alpha": alpha,
            "false_positive_fixed_sample": round(final_hits / sims, 3),
            "false_positive_stop_at_first_significant": round(any_hits / sims, 3)}


def sample_size_per_arm(base_rate: float, target_rate: float, alpha: float = 0.05, power: float = 0.8) -> int:
    """Users needed in EACH arm to detect a move from base_rate to target_rate with a two-sided
    two-proportion z-test (normal approximation). The inputs are the ones a sample size
    calculator asks for [S28]: baseline rate, minimum detectable effect (here the target
    rate), power and significance level. Other calculators use slightly different formulas, so
    expect answers within a few percent of each other, not identical. Rounded up.
    Raises ValueError for rates outside 0..1 (exclusive), equal rates, or alpha/power outside 0..1."""
    for r in (base_rate, target_rate):
        if not 0 < r < 1:
            raise ValueError("rates must be strictly between 0 and 1")
    if base_rate == target_rate:
        raise ValueError("base and target rates are equal: there is no effect to detect")
    if not (0 < alpha < 1 and 0 < power < 1):
        raise ValueError("alpha and power must be strictly between 0 and 1")
    z = NormalDist().inv_cdf
    pbar = (base_rate + target_rate) / 2
    spread = z(1 - alpha / 2) * math.sqrt(2 * pbar * (1 - pbar)) + z(power) * math.sqrt(
        base_rate * (1 - base_rate) + target_rate * (1 - target_rate))
    return math.ceil(spread ** 2 / (target_rate - base_rate) ** 2)


def simulated_power(base_rate: float, target_rate: float, n_per_arm: int, alpha: float = 0.05,
                    sims: int = 1000, seed: int = 21) -> float:
    """Share of simulated tests, with a REAL difference of target_rate - base_rate, that reach
    p < alpha at one final look with n_per_arm users per arm. Seeded, deterministic. Used to
    check a sample size: at the planned n this should land near the power you asked for."""
    if n_per_arm < 1 or sims < 1:
        raise ValueError("need at least one user per arm and one simulation")
    rng = random.Random(seed)
    hits = 0
    for _ in range(sims):
        ca = sum(rng.random() < base_rate for _ in range(n_per_arm))
        cb = sum(rng.random() < target_rate for _ in range(n_per_arm))
        hits += two_proportion_z(ca, n_per_arm, cb, n_per_arm)["p_value"] < alpha
    return round(hits / sims, 3)
