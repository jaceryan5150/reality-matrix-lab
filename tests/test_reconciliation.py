import unittest

from reality_matrix.experiment import run_spatial_hot_zone
from reality_matrix.reconciliation import CorrelationAwareReconciler
from reality_matrix.simulation import court_grid, synthetic_spatial_case


class ReconciliationTests(unittest.TestCase):
    def test_independent_signals_shrink_hot_zone(self):
        r = run_spatial_hot_zone(seed=7)
        prior = r["prior"]["hot_zone_area_95"]
        independent = r["runs"]["independent_only"]["belief"]["hot_zone_area_95"]
        self.assertLess(independent, prior)

    def test_correlation_aware_is_less_overconfident_than_naive(self):
        r = run_spatial_hot_zone(seed=7)
        aware = r["runs"]["correlation_aware_all"]["belief"]["hot_zone_area_95"]
        naive = r["runs"]["naive_all_independent"]["belief"]["hot_zone_area_95"]
        self.assertGreater(aware, naive)

    def test_duplicate_correlated_measurements_do_not_create_independent_votes(self):
        truth, observations = synthetic_spatial_case(seed=7)
        gps = [o for o in observations if o.correlation_group == "shared-indoor-gnss"]
        prior = court_grid()
        rec = CorrelationAwareReconciler()
        one, _ = rec.update(prior, [gps[0]])
        many, _ = rec.update(prior, gps)
        # More correlated samples may refine the group consensus, but should not collapse uncertainty by 8x.
        ratio = one.hot_zone_area_95 / many.hot_zone_area_95
        self.assertLess(ratio, 2.0)

    def test_contradictory_source_remains_visible_as_residual(self):
        r = run_spatial_hot_zone(seed=7)
        residuals = r["runs"]["correlation_aware_all"]["residuals"]
        bad = [x for x in residuals if x["observation_id"] == "bad-map-snap"]
        self.assertEqual(len(bad), 1)
        self.assertTrue(bad[0]["surprising"])

    def test_independent_constraints_improve_over_biased_correlated_gps(self):
        r = run_spatial_hot_zone(seed=7)
        gps_error = r["runs"]["correlated_gps_only"]["truth_error_m"]
        fused_error = r["runs"]["correlation_aware_all"]["truth_error_m"]
        self.assertLess(fused_error, gps_error)


if __name__ == "__main__":
    unittest.main()
