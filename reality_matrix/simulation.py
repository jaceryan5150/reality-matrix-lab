from __future__ import annotations

import numpy as np

from .beliefs import RealityBelief
from .types import Observation


COURT_WIDTH_M = 18.0
COURT_HEIGHT_M = 9.0


def court_grid(step: float = 0.15) -> RealityBelief:
    xs = np.arange(0.0, COURT_WIDTH_M + step / 2, step)
    ys = np.arange(0.0, COURT_HEIGHT_M + step / 2, step)
    xx, yy = np.meshgrid(xs, ys)
    points = np.column_stack([xx.ravel(), yy.ravel()])
    weights = np.ones(len(points), dtype=float)
    return RealityBelief(points, weights, evidence_version=0, diagnostics={"prior": "uniform regulation court"})


def synthetic_spatial_case(seed: int = 7) -> tuple[np.ndarray, list[Observation]]:
    rng = np.random.default_rng(seed)
    truth = np.array([8.2, 3.1])
    observations: list[Observation] = []

    # Eight phones share one environmental/systematic GPS bias. They are not eight independent truths.
    shared_bias = np.array([1.25, -0.75])
    for i in range(8):
        est = truth + shared_bias + rng.normal(0.0, 0.22, size=2)
        observations.append(
            Observation(
                observation_id=f"gps-{i}",
                modality="spatial",
                source=f"phone-{i}",
                timestamp=10.0,
                estimate_xy=(float(est[0]), float(est[1])),
                covariance=((0.75**2, 0.0), (0.0, 0.75**2)),
                correlation_group="shared-indoor-gnss",
                reliability=0.75,
                outlier_probability=0.04,
                metadata={"teacher_note": "shared multipath/systematic bias"},
            )
        )

    camera = truth + rng.normal(0.0, 0.30, size=2)
    observations.append(
        Observation(
            observation_id="camera-geometry",
            modality="video_geometry",
            source="gopro-derived-geometry",
            timestamp=10.0,
            estimate_xy=(float(camera[0]), float(camera[1])),
            covariance=((0.48**2, 0.0), (0.0, 0.48**2)),
            correlation_group="camera-geometry",
            reliability=0.95,
            outlier_probability=0.02,
        )
    )

    acoustic = truth + rng.normal(0.0, 0.45, size=2)
    observations.append(
        Observation(
            observation_id="audio-geometry",
            modality="acoustic",
            source="spatial-audio-derived",
            timestamp=10.0,
            estimate_xy=(float(acoustic[0]), float(acoustic[1])),
            covariance=((0.75**2, 0.0), (0.0, 0.75**2)),
            correlation_group="acoustic-array",
            reliability=0.85,
            outlier_probability=0.05,
        )
    )

    # Deliberately contradictory low-trust source. It must remain visible in residuals.
    observations.append(
        Observation(
            observation_id="bad-map-snap",
            modality="map_context",
            source="venue-map-snap",
            timestamp=10.0,
            estimate_xy=(14.2, 7.4),
            covariance=((1.1**2, 0.0), (0.0, 1.1**2)),
            correlation_group="map-context",
            reliability=0.35,
            outlier_probability=0.35,
            metadata={"intent": "adversarial contradictory channel"},
        )
    )

    return truth, observations
