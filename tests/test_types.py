import unittest

from reality_matrix.types import Observation


class ObservationTests(unittest.TestCase):
    def test_valid_observation(self):
        obs = Observation(
            observation_id="x",
            modality="test",
            source="sensor",
            timestamp=0.0,
            estimate_xy=(1.0, 2.0),
            covariance=((1.0, 0.0), (0.0, 1.0)),
            correlation_group="g",
        )
        obs.validate()

    def test_rejects_invalid_covariance(self):
        obs = Observation(
            observation_id="x",
            modality="test",
            source="sensor",
            timestamp=0.0,
            estimate_xy=(1.0, 2.0),
            covariance=((1.0, 0.0), (0.0, 0.0)),
            correlation_group="g",
        )
        with self.assertRaises(ValueError):
            obs.validate()


if __name__ == "__main__":
    unittest.main()
