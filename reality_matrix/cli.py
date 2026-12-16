from __future__ import annotations

import argparse
import json

from .experiment import run_spatial_hot_zone, write_result


def main() -> None:
    parser = argparse.ArgumentParser(prog="reality-matrix")
    sub = parser.add_subparsers(dest="command", required=True)

    exp = sub.add_parser("experiment")
    exp.add_argument("name", choices=["spatial"])
    exp.add_argument("--seed", type=int, default=7)
    exp.add_argument("--out", default="artifacts/spatial_hot_zone.json")

    args = parser.parse_args()
    if args.command == "experiment" and args.name == "spatial":
        result = run_spatial_hot_zone(args.seed)
        write_result(args.out, result)
        print(json.dumps({
            "written": args.out,
            "truth_xy": result["truth_xy"],
            "correlation_aware_error_m": result["runs"]["correlation_aware_all"]["truth_error_m"],
            "naive_error_m": result["runs"]["naive_all_independent"]["truth_error_m"],
            # independent (camera + acoustic) sensors alone, shown for honesty: on this
            # single default seed fusion wins, but across seeds 0-99 this column beats
            # correlation_aware in ~76% of runs. See README "Honest result".
            "independent_only_error_m": result["runs"]["independent_only"]["truth_error_m"],
            "correlation_aware_hot_zone_m2": result["runs"]["correlation_aware_all"]["belief"]["hot_zone_area_95"],
            "naive_hot_zone_m2": result["runs"]["naive_all_independent"]["belief"]["hot_zone_area_95"],
            "independent_only_hot_zone_m2": result["runs"]["independent_only"]["belief"]["hot_zone_area_95"],
        }, indent=2))


if __name__ == "__main__":
    main()
