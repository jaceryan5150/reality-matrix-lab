"""Convenience runner for the first falsification experiment."""

from reality_matrix.experiment import run_spatial_hot_zone, write_result


if __name__ == "__main__":
    result = run_spatial_hot_zone(seed=7)
    write_result("artifacts/spatial_hot_zone.json", result)
    print("wrote artifacts/spatial_hot_zone.json")
