from __future__ import annotations

import json
from pathlib import Path

from .observability import information_gain_area, truth_error
from .reconciliation import CorrelationAwareReconciler
from .simulation import court_grid, synthetic_spatial_case


def run_spatial_hot_zone(seed: int = 7) -> dict:
    truth, observations = synthetic_spatial_case(seed)
    prior = court_grid()
    reconciler = CorrelationAwareReconciler()

    gps = [o for o in observations if o.correlation_group == "shared-indoor-gnss"]
    independent = [o for o in observations if o.correlation_group in {"camera-geometry", "acoustic-array"}]

    corr_only, corr_res = reconciler.update(prior, gps)
    independent_only, ind_res = reconciler.update(prior, independent)
    fused, fused_res = reconciler.update(prior, observations)
    naive, naive_res = reconciler.update(prior, observations, naive_independence=True)

    def block(name, belief, residuals):
        return {
            "name": name,
            "belief": belief.summary(),
            "truth_error_m": truth_error(belief, truth),
            "information_gain_area_vs_prior": information_gain_area(prior, belief),
            "residuals": [r.__dict__ for r in residuals],
        }

    result = {
        "experiment": "spatial_hot_zone",
        "seed": seed,
        "truth_xy": truth.tolist(),
        "hypothesis": "Independent weak constraints should shrink the hot zone without correlated copies manufacturing certainty.",
        "null_hypothesis": "After accounting for correlation, additional weak signals do not improve recovery or calibration.",
        "prior": prior.summary(),
        "runs": {
            "correlated_gps_only": block("correlated_gps_only", corr_only, corr_res),
            "independent_only": block("independent_only", independent_only, ind_res),
            "correlation_aware_all": block("correlation_aware_all", fused, fused_res),
            "naive_all_independent": block("naive_all_independent", naive, naive_res),
        },
        "anti_confirmation": {
            "expected": "naive_all_independent should become more certain than justified because eight biased GPS observations are counted independently",
            "metric": "compare hot-zone area and truth error between correlation_aware_all and naive_all_independent",
        },
    }
    return result


def write_result(path: str | Path, result: dict) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
