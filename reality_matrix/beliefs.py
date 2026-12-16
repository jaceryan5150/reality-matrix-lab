from __future__ import annotations

from dataclasses import dataclass, field
import math

import numpy as np


@dataclass(frozen=True)
class RealityBelief:
    particles_xy: np.ndarray
    weights: np.ndarray
    evidence_version: int = 0
    observation_ids: tuple[str, ...] = ()
    diagnostics: dict = field(default_factory=dict)

    def __post_init__(self) -> None:
        p = np.asarray(self.particles_xy, dtype=float)
        w = np.asarray(self.weights, dtype=float)
        if p.ndim != 2 or p.shape[1] != 2:
            raise ValueError("particles_xy must be N x 2")
        if w.ndim != 1 or len(w) != len(p):
            raise ValueError("weights must have one value per particle")
        s = float(w.sum())
        if not np.isfinite(s) or s <= 0:
            raise ValueError("weights must sum to a positive finite value")
        object.__setattr__(self, "particles_xy", p)
        object.__setattr__(self, "weights", w / s)

    @property
    def mean(self) -> np.ndarray:
        return np.average(self.particles_xy, axis=0, weights=self.weights)

    @property
    def covariance(self) -> np.ndarray:
        d = self.particles_xy - self.mean
        return (d.T * self.weights) @ d

    @property
    def effective_sample_size(self) -> float:
        return float(1.0 / np.sum(self.weights ** 2))

    def radius_quantile(self, q: float = 0.95) -> float:
        d = np.linalg.norm(self.particles_xy - self.mean, axis=1)
        order = np.argsort(d)
        cum = np.cumsum(self.weights[order])
        idx = int(np.searchsorted(cum, q, side="left"))
        idx = min(idx, len(order) - 1)
        return float(d[order[idx]])

    @property
    def hot_zone_area_95(self) -> float:
        # 95% ellipse for a 2D Gaussian approximation: chi-square_2(.95) = 5.991
        det = max(float(np.linalg.det(self.covariance)), 0.0)
        return float(math.pi * 5.991 * math.sqrt(det))

    def summary(self) -> dict:
        return {
            "evidence_version": self.evidence_version,
            "mean_xy": [float(x) for x in self.mean],
            "covariance": self.covariance.tolist(),
            "hot_zone_area_95": self.hot_zone_area_95,
            "radius_95": self.radius_quantile(0.95),
            "effective_sample_size": self.effective_sample_size,
            "observation_ids": list(self.observation_ids),
            "diagnostics": self.diagnostics,
        }
