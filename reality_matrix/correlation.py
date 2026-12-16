from __future__ import annotations

from collections import defaultdict
from typing import Iterable

from .types import Observation


def group_observations(observations: Iterable[Observation]) -> dict[str, list[Observation]]:
    groups: dict[str, list[Observation]] = defaultdict(list)
    for obs in observations:
        obs.validate()
        groups[obs.correlation_group].append(obs)
    return dict(groups)
