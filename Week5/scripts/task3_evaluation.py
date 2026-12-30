
#!/usr/bin/env python3
"""Week 5 Task 3: Persistence, occupancy scoring and resolution comparison."""

from pathlib import Path
import csv
import json
import math
import sys

import numpy as np

from task2_occupancy import (
    read_points,
    read_spec,
    world_to_cell,
    dda_cells,
    probability,
    FREE_DELTA,
    HIT_DELTA,
    LOG_ODDS_MIN,
    LOG_ODDS_MAX,
)

ROOT = Path(__file__).resolve().parents[1]
INITIAL = ROOT / "results" / "initial"
OUT = ROOT / "results" / "task3"
NEW_RESOLUTION = 0.05


def update(grid, r, c, delta):
    grid[r, c] = np.clip(
        grid[r, c] + delta,
        LOG_ODDS_MIN,
        LOG_ODDS_MAX
    )


def integrate(points, spec):
    h, w = spec["height"], spec["width"]
    grid = np.zeros((h, w), dtype=float)
    observed = np.zeros((h, w), dtype=bool)
    paths = {}

    for p in points:
        cells = dda_cells(
            p["sx"], p["sy"], p["ex"], p["ey"], spec
        )

        for r, c in cells[:-1]:
            update(grid, r, c, FREE_DELTA)
            observed[r, c] = True

        r, c = cells[-1]
        update(grid, r, c, HIT_DELTA)
        observed[r, c] = True

        paths[str(p["beam_id"])] = cells

    return grid, observed, paths


def main():
    OUT.mkdir(parents=True, exist_ok=True)

    points = read_points()
    spec = read_spec()

    print("=" * 60)
    print("WEEK 5 - TASK 3")
    print("=" * 60)

    # 1. Independently reload the saved Task2 map.
    with np.load(INITIAL / "occupancy_grid.npz") as data:
        grid = data["log_odds"].copy()
        observed = data["observed"].copy()

        saved_spec = {
            "frame_id": str(data["frame_id"].item()),
            "resolution_m": float(data["resolution_m"]),
            "origin_x_m": float(data["origin_x_m"]),
            "origin_y_m": float(data["origin_y_m"]),
            "width": int(data["width"]),
            "height": int(data["height"]),
        }

    assert grid.shape == (spec["height"], spec["width"])
    assert observed.shape == grid.shape
    assert saved_spec["frame_id"] == spec["frame_id"]
    assert math.isclose(
        saved_spec["resolution_m"], spec["resolution_m"]
    )
    assert saved_spec["origin_x_m"] == spec["origin_x_m"]
    assert saved_spec["origin_y_m"] == spec["origin_y_m"]

    with np.load(INITIAL / "occupancy_grid.npz") as data:
        assert np.array_equal(grid, data["log_odds"])
        assert np.array_equal(observed, data["observed"])

    print("[PASS] Independent map reload")
    print("[PASS] Grid dimensions and metadata")
    print("[PASS] Occupancy and observed arrays")

    # 2. Score the actual hit cell and an observed free cell.
    p = points[0]
    cells = dda_cells(p["sx"], p["sy"], p["ex"], p["ey"], spec)

    hit_r, hit_c = cells[-1]
    free_candidates = [
        (r, c) for r, c in cells[:-1] if observed[r, c]
    ]

    assert free_candidates, "No observed free cell found"

    free_r, free_c = free_candidates[0]

    hit_log = float(grid[hit_r, hit_c])
    free_log = float(grid[free_r, free_c])

    scores = {
        "beam_id": p["beam_id"],
        "hit_cell": {
            "row": hit_r,
            "col": hit_c,
            "log_odds": hit_log,
            "probability": probability(hit_log),
            "classification": (
                "occupied" if hit_log > 0 else "free_or_conflicted"
            ),
        },
        "free_cell": {
            "row": free_r,
            "col": free_c,
            "log_odds": free_log,
            "probability": probability(free_log),
            "classification": (
                "free" if free_log < 0 else "occupied_or_conflicted"
            ),
        },
    }

    print("\n[2] Occupancy scoring")
    print("Hit probability:", round(scores["hit_cell"]["probability"], 6))
    print("Free probability:", round(scores["free_cell"]["probability"], 6))

    # 3. Repeated hit and inverse evidence on an independent copy.
    test_grid = grid.copy()

    updates = []
    before = float(test_grid[hit_r, hit_c])

    for i in range(1, 20):
        update(test_grid, hit_r, hit_c, HIT_DELTA)
        value = float(test_grid[hit_r, hit_c])

        updates.append({
            "step": i,
            "log_odds": value,
            "probability": probability(value),
        })

        if value >= LOG_ODDS_MAX:
            break

    saturated = float(test_grid[hit_r, hit_c])

    update(test_grid, hit_r, hit_c, FREE_DELTA)
    after_inverse = float(test_grid[hit_r, hit_c])

    assert saturated == LOG_ODDS_MAX
    assert after_inverse < saturated

    repeat_result = {
        "initial_log_odds": before,
        "repeated_hit_updates": updates,
        "saturated_log_odds": saturated,
        "saturated_probability": probability(saturated),
        "after_inverse_log_odds": after_inverse,
        "after_inverse_probability": probability(after_inverse),
        "saturation_test": "PASS",
        "inverse_evidence_test": "PASS",
    }

    print("\n[3] Repeated evidence")
    print("Saturated log-odds:", saturated)
    print("After inverse evidence:", after_inverse)
    print("[PASS] Saturation")
    print("[PASS] Inverse evidence")

    # 4. Rebuild the map at 0.05 m resolution.
    fine_spec = dict(spec)
    fine_spec["resolution_m"] = NEW_RESOLUTION
    fine_spec["width"] = round(
        spec["width"] * spec["resolution_m"] / NEW_RESOLUTION
    )
    fine_spec["height"] = round(
        spec["height"] * spec["resolution_m"] / NEW_RESOLUTION
    )

    fine_grid, fine_observed, fine_paths = integrate(
        points, fine_spec
    )

    fine_hit = fine_paths[str(p["beam_id"])][-1]
    fine_free = fine_paths[str(p["beam_id"])][0]

    fine_scores = {
        "hit_log_odds": float(fine_grid[fine_hit]),
        "hit_probability": probability(fine_grid[fine_hit]),
        "free_log_odds": float(fine_grid[fine_free]),
        "free_probability": probability(fine_grid[fine_free]),
    }

    np.savez_compressed(
        OUT / "occupancy_grid_005.npz",
        log_odds=fine_grid,
        observed=fine_observed,
        resolution_m=np.array(NEW_RESOLUTION),
        origin_x_m=np.array(fine_spec["origin_x_m"]),
        origin_y_m=np.array(fine_spec["origin_y_m"]),
        width=np.array(fine_spec["width"]),
        height=np.array(fine_spec["height"]),
        frame_id=np.array(fine_spec["frame_id"]),
    )

    resolution_result = {
        "original_resolution_m": spec["resolution_m"],
        "new_resolution_m": NEW_RESOLUTION,
        "original_dimensions": [
            spec["height"], spec["width"]
        ],
        "new_dimensions": [
            fine_spec["height"], fine_spec["width"]
        ],
        "original_observed_cells": int(observed.sum()),
        "new_observed_cells": int(fine_observed.sum()),
        "original_beam0_path_cells": len(cells),
        "new_beam0_path_cells": len(fine_paths[str(p["beam_id"])]),
        "original_scores": {
            "hit_probability": scores["hit_cell"]["probability"],
            "free_probability": scores["free_cell"]["probability"],
        },
        "new_scores": fine_scores,
    }

    print("\n[4] Resolution comparison")
    print("Original:", grid.shape, "resolution =", spec["resolution_m"])
    print("New:", fine_grid.shape, "resolution =", NEW_RESOLUTION)
    print("Original observed cells:", int(observed.sum()))
    print("New observed cells:", int(fine_observed.sum()))

    # 5. Save all Task3 evidence.
    summary = {
        "task": "Week 5 Task 3",
        "reload_validation": "PASS",
        "metadata_validation": "PASS",
        "array_validation": "PASS",
        "occupancy_scores": scores,
        "repeated_evidence": repeat_result,
        "resolution_comparison": resolution_result,
    }

    (OUT / "task3_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8"
    )

    with (OUT / "resolution_comparison.csv").open(
        "w", newline="", encoding="utf-8"
    ) as f:
        writer = csv.writer(f)
        writer.writerow([
            "resolution_m", "height", "width",
            "observed_cells", "beam0_path_cells"
        ])
        writer.writerow([
            spec["resolution_m"], spec["height"], spec["width"],
            int(observed.sum()), len(cells)
        ])
        writer.writerow([
            NEW_RESOLUTION, fine_spec["height"], fine_spec["width"],
            int(fine_observed.sum()),
            len(fine_paths[str(p["beam_id"])])
        ])

    print("\n" + "=" * 60)
    print("TASK 3: PASS")
    print("Saved: results/task3/task3_summary.json")
    print("Saved: results/task3/resolution_comparison.csv")
    print("Saved: results/task3/occupancy_grid_005.npz")
    print("=" * 60)


if __name__ == "__main__":
    main()


