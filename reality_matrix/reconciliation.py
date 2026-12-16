from __future__ import annotations

import math
from typing import Iterable

import numpy as np

from .beliefs import RealityBelief
from .correlation import group_observations
from .types import Observation, Residual


def _log_gaussian(points: np.ndarray, mean: np.ndarray, cov: np.ndarray) -> np.ndarray:
    inv = np.linalg.inv(cov)
    det = float(np.linalg.det(cov))
    d = points - mean
    quad = np.einsum("...i,ij,...j->...", d, inv, d)
    return -0.5 * (quad + math.log(((2 * math.pi) ** 2) * det))


def _mixture_log_likelihood(
    points: np.ndarray,
    obs: Observation,
    uniform_density: float,
) -> np.ndarray:
    log_g = _log_gaussian(points, obs.mean(), obs.cov())
    p = obs.outlier_probability
    # mixture: (1-p) gaussian + p broad/uniform contamination
    a = np.log(max(1.0 - p, 1e-12)) + log_g
    b = np.log(max(p * uniform_density, 1e-300)) * np.ones_like(log_g)
    m = np.maximum(a, b)
    return m + np.log(np.exp(a - m) + np.exp(b - m))


class CorrelationAwareReconciler:
    """Fuse observations while preventing correlated copies from voting independently.

    Within a correlation group, evidence is combined by a reliability-weighted geometric
    mean of likelihoods. Across independent groups, group likelihoods multiply.

    Note: this de-duplication holds only WITHIN a single ``update()`` call. The
    reconciler does not track observations across calls, so re-submitting the same
    observations in a later ``update()`` re-applies their likelihood and can shrink
    the hot zone with no new information (see docs/FAILURE_MODES.md).
    """

    def update(
        self,
        prior: RealityBelief,
        observations: Iterable[Observation],
        *,
        naive_independence: bool = False,
    ) -> tuple[RealityBelief, list[Residual]]:
        observations = list(observations)
        if not observations:
            return prior, []

        points = prior.particles_xy
        x_span = max(float(points[:, 0].max() - points[:, 0].min()), 1e-9)
        y_span = max(float(points[:, 1].max() - points[:, 1].min()), 1e-9)
        uniform_density = 1.0 / (x_span * y_span)

        log_weight = np.log(np.maximum(prior.weights, 1e-300))
        groups = group_observations(observations)
        group_diagnostics = {}

        if naive_independence:
            for obs in observations:
                log_weight += obs.reliability * _mixture_log_likelihood(points, obs, uniform_density)
        else:
            for group_name, group in groups.items():
                logs = []
                reliabilities = []
                for obs in group:
                    logs.append(_mixture_log_likelihood(points, obs, uniform_density))
                    reliabilities.append(obs.reliability)
                stack = np.vstack(logs)
                rel = np.asarray(reliabilities, dtype=float)
                # Geometric mean: duplicate correlated measurements cannot create unlimited certainty.
                group_log = np.average(stack, axis=0, weights=rel)
                log_weight += group_log
                group_diagnostics[group_name] = {
                    "count": len(group),
                    "effective_vote": 1.0,
                    "sources": [o.source for o in group],
                }

        log_weight -= float(np.max(log_weight))
        weights = np.exp(log_weight)
        weights /= weights.sum()

        posterior = RealityBelief(
            particles_xy=points,
            weights=weights,
            evidence_version=prior.evidence_version + 1,
            observation_ids=prior.observation_ids + tuple(o.observation_id for o in observations),
            diagnostics={
                "naive_independence": naive_independence,
                "correlation_groups": group_diagnostics,
            },
        )
        residuals = self.residuals(posterior, observations)
        return posterior, residuals

    @staticmethod
    def residuals(belief: RealityBelief, observations: Iterable[Observation]) -> list[Residual]:
        result = []
        for obs in observations:
            delta = obs.mean() - belief.mean
            inv = np.linalg.inv(obs.cov())
            maha = float(math.sqrt(max(float(delta.T @ inv @ delta), 0.0)))
            result.append(
                Residual(
                    observation_id=obs.observation_id,
                    source=obs.source,
                    correlation_group=obs.correlation_group,
                    delta_xy=(float(delta[0]), float(delta[1])),
                    mahalanobis=maha,
                    surprising=maha >= 3.0,
                )
            )
        return result
