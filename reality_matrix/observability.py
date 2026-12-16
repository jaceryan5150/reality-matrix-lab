from __future__ import annotations

import numpy as np

from .beliefs import RealityBelief


def truth_error(belief: RealityBelief, truth_xy: np.ndarray) -> float:
    return float(np.linalg.norm(belief.mean - np.asarray(truth_xy, dtype=float)))


def information_gain_area(prior: RealityBelief, posterior: RealityBelief) -> float:
    if posterior.hot_zone_area_95 <= 0:
        return float("inf")
    return float(prior.hot_zone_area_95 / posterior.hot_zone_area_95)
