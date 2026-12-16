from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal

import numpy as np


@dataclass(frozen=True)
class Observation:
    observation_id: str
    modality: str
    source: str
    timestamp: float
    estimate_xy: tuple[float, float]
    covariance: tuple[tuple[float, float], tuple[float, float]]
    correlation_group: str
    reliability: float = 1.0
    outlier_probability: float = 0.02
    metadata: dict[str, Any] = field(default_factory=dict)
    provenance_parent_ids: tuple[str, ...] = ()

    def mean(self) -> np.ndarray:
        return np.asarray(self.estimate_xy, dtype=float)

    def cov(self) -> np.ndarray:
        c = np.asarray(self.covariance, dtype=float)
        if c.shape != (2, 2):
            raise ValueError("covariance must be 2x2")
        return c

    def validate(self) -> None:
        if not 0.0 < self.reliability <= 1.0:
            raise ValueError("reliability must be in (0, 1]")
        if not 0.0 <= self.outlier_probability < 1.0:
            raise ValueError("outlier_probability must be in [0, 1)")
        if np.linalg.det(self.cov()) <= 0:
            raise ValueError("covariance must be positive definite")


@dataclass(frozen=True)
class Constraint:
    constraint_id: str
    domain: str
    kind: Literal["hard", "soft"]
    description: str
    confidence: float = 1.0


@dataclass(frozen=True)
class Residual:
    observation_id: str
    source: str
    correlation_group: str
    delta_xy: tuple[float, float]
    mahalanobis: float
    surprising: bool
