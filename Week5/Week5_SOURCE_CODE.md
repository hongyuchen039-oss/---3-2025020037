# Week5 - Complete Source Code

Student: 陈虹宇  
Student ID: 2025020037


## scripts/task1_grid.py

```python
#!/usr/bin/env python3
"""Week 5 Task 1: map base_link metric coordinates to occupancy-grid indices."""
from pathlib import Path
import csv, json, math

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "points_base.csv"
OUT = ROOT / "results" / "initial"
RESOLUTION = 0.10  # metres per cell
MARGIN = 0.50      # metres around measured ray endpoints

def load_points():
    with INPUT.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    required = {"beam_id", "origin_x_m", "origin_y_m", "hit_x_m", "hit_y_m"}
    if not rows or not required.issubset(rows[0]):
        raise ValueError(f"Input must contain columns: {sorted(required)}")
    points=[]
    for row in rows:
        points.append({
            "beam_id": int(row["beam_id"]),
            "origin_x_m": float(row["origin_x_m"]),
            "origin_y_m": float(row["origin_y_m"]),
            "hit_x_m": float(row["hit_x_m"]),
            "hit_y_m": float(row["hit_y_m"]),
        })
    return points

def build_spec(points, resolution=RESOLUTION, margin=MARGIN):
    xs=[p[k] for p in points for k in ("origin_x_m","hit_x_m")]
    ys=[p[k] for p in points for k in ("origin_y_m","hit_y_m")]
    # Align the lower-left map origin to an exact resolution multiple.
    ox=math.floor((min(xs)-margin)/resolution)*resolution
    oy=math.floor((min(ys)-margin)/resolution)*resolution
    width=math.ceil((max(xs)+margin-ox)/resolution)
    height=math.ceil((max(ys)+margin-oy)/resolution)
    return {
        "frame_id":"base_link",
        "resolution_m":resolution,
        "origin_x_m":round(ox,10),
        "origin_y_m":round(oy,10),
        "width":int(width),
        "height":int(height),
        "array_layout":"grid[row_y, col_x]",
        "x_axis":"column",
        "y_axis":"row",
        "margin_m":margin,
        "coordinate_bounds_m":{
            "min_x":min(xs),"max_x":max(xs),
            "min_y":min(ys),"max_y":max(ys)
        }
    }

def world_to_cell(x,y,spec):
    col=math.floor((x-spec["origin_x_m"])/spec["resolution_m"])
    row=math.floor((y-spec["origin_y_m"])/spec["resolution_m"])
    inside=(0 <= col < spec["width"] and 0 <= row < spec["height"])
    return row,col,inside

def cell_center(row,col,spec):
    r=spec["resolution_m"]
    return (spec["origin_x_m"]+(col+0.5)*r,
            spec["origin_y_m"]+(row+0.5)*r)

def main():
    points=load_points()
    ids=[p["beam_id"] for p in points]
    if len(ids)!=len(set(ids)):
        raise ValueError("Duplicate beam_id detected")
    spec=build_spec(points)
    pairs=[]
    for p in points:
        sr,sc,sok=world_to_cell(p["origin_x_m"],p["origin_y_m"],spec)
        er,ec,eok=world_to_cell(p["hit_x_m"],p["hit_y_m"],spec)
        if not (sok and eok):
            raise AssertionError(f"Beam {p['beam_id']} endpoint outside map")
        sx,sy=cell_center(sr,sc,spec)
        ex,ey=cell_center(er,ec,spec)
        start_err=[sx-p["origin_x_m"],sy-p["origin_y_m"]]
        end_err=[ex-p["hit_x_m"],ey-p["hit_y_m"]]
        assert abs(start_err[0]) <= RESOLUTION/2 + 1e-9
        assert abs(start_err[1]) <= RESOLUTION/2 + 1e-9
        assert abs(end_err[0]) <= RESOLUTION/2 + 1e-9
        assert abs(end_err[1]) <= RESOLUTION/2 + 1e-9
        pairs.append({
            "beam_id":p["beam_id"],
            "start_row":sr,"start_col":sc,
            "end_row":er,"end_col":ec,
            "start_center_x_m":sx,"start_center_y_m":sy,
            "end_center_x_m":ex,"end_center_y_m":ey,
            "start_error_x_m":start_err[0],"start_error_y_m":start_err[1],
            "end_error_x_m":end_err[0],"end_error_y_m":end_err[1]
        })

    # Explicit boundary tests: map origin, last cell centre, exact upper edge,
    # and negative world x that is nevertheless inside this map.
    right_edge=spec["origin_x_m"]+spec["width"]*RESOLUTION
    top_edge=spec["origin_y_m"]+spec["height"]*RESOLUTION
    tests={
        "origin_maps_to_first_cell":world_to_cell(spec["origin_x_m"],spec["origin_y_m"],spec)[:2]==(0,0),
        "last_cell_center_inside":world_to_cell(right_edge-RESOLUTION/2,top_edge-RESOLUTION/2,spec)[2],
        "exact_right_edge_outside":not world_to_cell(right_edge,0.0,spec)[2],
        "exact_top_edge_outside":not world_to_cell(0.0,top_edge,spec)[2],
        "negative_x_beam6_inside":world_to_cell(points[-1]["hit_x_m"],points[-1]["hit_y_m"],spec)[2],
        "negative_x_beam6_value_m":points[-1]["hit_x_m"],
    }
    if not all(v for k,v in tests.items() if isinstance(v,bool)):
        raise AssertionError(f"Boundary test failed: {tests}")

    OUT.mkdir(parents=True,exist_ok=True)
    (OUT/"grid_spec.json").write_text(json.dumps(spec,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    (OUT/"boundary_tests.json").write_text(json.dumps(tests,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    with (OUT/"cell_pairs.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(pairs[0]))
        w.writeheader(); w.writerows(pairs)
    with (OUT/"cell_pairs.json").open("w",encoding="utf-8") as f:
        json.dump(pairs,f,indent=2,ensure_ascii=False); f.write("\n")
    print("TASK 1: PASS")
    print(f"input beams: {len(points)}; preserved IDs: {ids}")
    print(f"coordinate x range: {min(spec['coordinate_bounds_m']['min_x'],spec['coordinate_bounds_m']['max_x']):.6f} .. {spec['coordinate_bounds_m']['max_x']:.6f} m")
    print(f"coordinate y range: {spec['coordinate_bounds_m']['min_y']:.6f} .. {spec['coordinate_bounds_m']['max_y']:.6f} m")
    print(f"resolution: {RESOLUTION:.2f} m/cell")
    print(f"origin: ({spec['origin_x_m']:.2f}, {spec['origin_y_m']:.2f}) m")
    print(f"grid: width={spec['width']}, height={spec['height']}, array shape=({spec['height']}, {spec['width']})")
    print("boundary tests:", tests)
    print("saved: results/initial/grid_spec.json, cell_pairs.csv, cell_pairs.json, boundary_tests.json")

if __name__=="__main__":
    main()
```


## scripts/task2_occupancy.py

```python
#!/usr/bin/env python3
"""Week 5 Task 2: DDA ray traversal and log-odds occupancy updates."""
from pathlib import Path
import csv, json, math
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
INITIAL = ROOT / "results" / "initial"
OUT = ROOT / "results" / "initial"
IMAGE = ROOT / "images"
FREE_DELTA = -0.40
HIT_DELTA = 0.85
LOG_ODDS_MIN = -4.0
LOG_ODDS_MAX = 4.0
INITIAL_LOG_ODDS = 0.0

def read_points():
    with (DATA / "points_base.csv").open(newline="", encoding="utf-8-sig") as f:
        rows=list(csv.DictReader(f))
    return [{
        "beam_id":int(r["beam_id"]),
        "sx":float(r["origin_x_m"]), "sy":float(r["origin_y_m"]),
        "ex":float(r["hit_x_m"]), "ey":float(r["hit_y_m"])
    } for r in rows]

def read_spec():
    return json.loads((INITIAL/"grid_spec.json").read_text(encoding="utf-8"))

def world_to_cell(x,y,s):
    c=math.floor((x-s["origin_x_m"])/s["resolution_m"])
    r=math.floor((y-s["origin_y_m"])/s["resolution_m"])
    if not (0 <= r < s["height"] and 0 <= c < s["width"]):
        raise ValueError(f"Coordinate ({x:.6f},{y:.6f}) outside map")
    return r,c

def dda_cells(x0,y0,x1,y1,s):
    """Amanatides-Woo grid traversal. At exact corner crossings, step diagonally."""
    r0,c0=world_to_cell(x0,y0,s)
    r1,c1=world_to_cell(x1,y1,s)
    cells=[(r0,c0)]
    if (r0,c0)==(r1,c1):
        return cells
    res=s["resolution_m"]
    dx=x1-x0; dy=y1-y0
    step_x=1 if dx>0 else (-1 if dx<0 else 0)
    step_y=1 if dy>0 else (-1 if dy<0 else 0)
    inf=float("inf")
    if step_x:
        next_x=s["origin_x_m"]+(c0+(1 if step_x>0 else 0))*res
        t_max_x=(next_x-x0)/dx
        t_delta_x=res/abs(dx)
    else:
        t_max_x=inf; t_delta_x=inf
    if step_y:
        next_y=s["origin_y_m"]+(r0+(1 if step_y>0 else 0))*res
        t_max_y=(next_y-y0)/dy
        t_delta_y=res/abs(dy)
    else:
        t_max_y=inf; t_delta_y=inf
    r,c=r0,c0
    limit=s["width"]+s["height"]+10
    for _ in range(limit):
        if (r,c)==(r1,c1): break
        if abs(t_max_x-t_max_y) < 1e-12:
            c+=step_x; r+=step_y
            t_max_x+=t_delta_x; t_max_y+=t_delta_y
        elif t_max_x < t_max_y:
            c+=step_x; t_max_x+=t_delta_x
        else:
            r+=step_y; t_max_y+=t_delta_y
        if not (0 <= r < s["height"] and 0 <= c < s["width"]):
            raise RuntimeError("DDA traversal left map before reaching endpoint")
        if (r,c)!=cells[-1]:
            cells.append((r,c))
    else:
        raise RuntimeError("DDA traversal exceeded safety limit")
    if cells[-1]!=(r1,c1):
        raise RuntimeError(f"DDA endpoint mismatch: {cells[-1]} != {(r1,c1)}")
    return cells

def probability(log_odds):
    return 1.0/(1.0+math.exp(-float(log_odds)))

def apply_delta(log_grid, observed, r, c, delta):
    before=float(log_grid[r,c])
    after=max(LOG_ODDS_MIN,min(LOG_ODDS_MAX,before+delta))
    log_grid[r,c]=after
    observed[r,c]=True
    return before,after,probability(before),probability(after)

def main():
    points=read_points(); spec=read_spec()
    h,w=spec["height"],spec["width"]
    log_grid=np.full((h,w),INITIAL_LOG_ODDS,dtype=float)
    observed=np.zeros((h,w),dtype=bool)
    records=[]; ray_summaries={}
    for p in points:
        cells=dda_cells(p["sx"],p["sy"],p["ex"],p["ey"],spec)
        # Endpoint is occupied. Every preceding traversed cell is free.
        free_cells=cells[:-1]
        hit_cell=cells[-1]
        if not free_cells and len(cells)==1:
            # Start and endpoint share a cell: apply exactly one occupied update.
            pass
        for idx,(r,c) in enumerate(free_cells):
            before,after,pb,pa=apply_delta(log_grid,observed,r,c,FREE_DELTA)
            records.append({
                "beam_id":p["beam_id"],"sequence":idx,"row":r,"col":c,
                "cell_role":"free_traversal","delta":FREE_DELTA,
                "log_odds_before":before,"log_odds_after":after,
                "probability_before":pb,"probability_after":pa
            })
        r,c=hit_cell
        before,after,pb,pa=apply_delta(log_grid,observed,r,c,HIT_DELTA)
        records.append({
            "beam_id":p["beam_id"],"sequence":len(cells)-1,"row":r,"col":c,
            "cell_role":"occupied_hit","delta":HIT_DELTA,
            "log_odds_before":before,"log_odds_after":after,
            "probability_before":pb,"probability_after":pa
        })
        ray_summaries[str(p["beam_id"])] = {
            "traversed_cells":len(cells),
            "free_updates":len(free_cells),
            "hit_cell":{"row":r,"col":c},
            "path":[{"row":rr,"col":cc} for rr,cc in cells]
        }

    # Explicit algorithm edge tests on independent arrays.
    test_log=np.zeros((h,w),dtype=float); test_obs=np.zeros((h,w),dtype=bool)
    same_start=(p0:=points[0])["sx"],p0["sy"]
    same_cell_end=(same_start[0]+0.01,same_start[1]+0.01)
    same_cells=dda_cells(*same_start,*same_cell_end,spec)
    same_log=np.zeros((h,w),dtype=float); same_obs=np.zeros((h,w),dtype=bool)
    same_r,same_c=same_cells[-1]
    apply_delta(same_log,same_obs,same_r,same_c,HIT_DELTA)
    same_cell_test=(len(same_cells)==1 and abs(same_log[same_r,same_c]-HIT_DELTA)<1e-12)
    unknown_test=(not observed[0,0]) if not (0 <= 0 < h and 0 <= 0 < w) else (not observed[0,0])
    # Check that a never-observed cell remains explicitly unknown.
    unknown_indices=np.argwhere(~observed)
    if len(unknown_indices)==0:
        raise AssertionError("Expected some unobserved cells")
    summary={
        "frame_id":spec["frame_id"],"resolution_m":spec["resolution_m"],
        "width":w,"height":h,
        "initial_log_odds":INITIAL_LOG_ODDS,
        "free_log_odds_increment":FREE_DELTA,
        "occupied_log_odds_increment":HIT_DELTA,
        "log_odds_clamp":[LOG_ODDS_MIN,LOG_ODDS_MAX],
        "probability_formula":"1 / (1 + exp(-log_odds))",
        "probability_unknown":None,
        "beam_count":len(points),
        "observed_cell_count":int(observed.sum()),
        "unknown_cell_count":int((~observed).sum()),
        "free_or_conflicted_observed_cell_count":int(np.sum(observed & (log_grid<=0))),
        "occupied_observed_cell_count":int(np.sum(observed & (log_grid>0))),
        "same_cell_single_hit_test":"PASS" if same_cell_test else "FAIL",
        "unknown_cell_preservation_test":"PASS" if len(unknown_indices)>0 else "FAIL",
        "ray_summaries":ray_summaries
    }
    if not same_cell_test or len(unknown_indices)==0:
        raise AssertionError("Task 2 edge test failed")

    OUT.mkdir(parents=True,exist_ok=True); IMAGE.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(OUT/"occupancy_grid.npz",
        log_odds=log_grid, observed=observed,
        resolution_m=np.array(spec["resolution_m"]),
        origin_x_m=np.array(spec["origin_x_m"]),
        origin_y_m=np.array(spec["origin_y_m"]),
        width=np.array(w),height=np.array(h),
        frame_id=np.array(spec["frame_id"]))
    (OUT/"occupancy_grid_metadata.json").write_text(
        json.dumps({k:v for k,v in summary.items() if k!="ray_summaries"},indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    (OUT/"ray_summaries.json").write_text(json.dumps(ray_summaries,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    with (OUT/"cell_update_log.csv").open("w",newline="",encoding="utf-8") as f:
        writer=csv.DictWriter(f,fieldnames=list(records[0]))
        writer.writeheader(); writer.writerows(records)
    (OUT/"task2_summary.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")

    # Plot: unknown grey, observed cells shown by occupancy probability.
    masked=np.ma.array(log_grid,mask=~observed)
    fig,ax=plt.subplots(figsize=(10,8))
    ax.set_facecolor("#bdbdbd")
    im=ax.imshow(masked,origin="lower",interpolation="nearest",
        extent=[spec["origin_x_m"],spec["origin_x_m"]+w*spec["resolution_m"],
                spec["origin_y_m"],spec["origin_y_m"]+h*spec["resolution_m"]],
        cmap="RdYlBu_r",vmin=LOG_ODDS_MIN,vmax=LOG_ODDS_MAX,aspect="equal")
    plt.colorbar(im,ax=ax,label="Log-odds (observed cells)")
    for p in points:
        ax.plot([p["sx"],p["ex"]],[p["sy"],p["ey"]],"k--",alpha=.55,linewidth=.8)
        ax.scatter([p["ex"]],[p["ey"]],s=24,c="red",edgecolors="black",linewidths=.3)
    ax.scatter([points[0]["sx"]],[points[0]["sy"]],marker="*",s=180,c="lime",edgecolors="black",label="LiDAR origin")
    ax.set_title("Week 5 - Occupancy Grid after 7 LiDAR Rays")
    ax.set_xlabel("X base (m)"); ax.set_ylabel("Y base (m)")
    ax.grid(alpha=.15); ax.legend(loc="upper left")
    fig.tight_layout(); fig.savefig(IMAGE/"05_occupancy_grid.png",dpi=220); plt.close(fig)

    # Audit the first actual beam's every cell and its update before/after values.
    first=[r for r in records if r["beam_id"]==points[0]["beam_id"]]
    with (OUT/"beam0_audit.csv").open("w",newline="",encoding="utf-8") as f:
        writer=csv.DictWriter(f,fieldnames=list(first[0]))
        writer.writeheader(); writer.writerows(first)
    print("TASK 2: PASS")
    print(f"beams integrated: {len(points)}")
    print(f"observed cells: {int(observed.sum())}")
    print(f"unknown cells: {int((~observed).sum())}")
    print(f"free/occupied increments: {FREE_DELTA:+.2f} / {HIT_DELTA:+.2f}")
    print(f"log-odds clamp: [{LOG_ODDS_MIN:.1f}, {LOG_ODDS_MAX:.1f}]")
    print(f"same-cell hit test: {'PASS' if same_cell_test else 'FAIL'}")
    print(f"unknown-cell test: {'PASS' if len(unknown_indices)>0 else 'FAIL'}")
    print("saved: results/initial/occupancy_grid.npz, cell_update_log.csv, beam0_audit.csv, task2_summary.json")
    print("saved: images/05_occupancy_grid.png")

if __name__=="__main__":
    main()
```


## scripts/task3_evaluation.py

```python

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
```


## scripts/task3_validation_extension.py

```python
#!/usr/bin/env python3
"""Additional independent validation for Week 5 Task 3."""
import sys, json, math
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from task2_occupancy import read_points, read_spec, world_to_cell, probability
ROOT=Path(__file__).resolve().parents[1]
MAP=ROOT/"results/initial/occupancy_grid.npz"
OUT=ROOT/"results/task3"
OUT.mkdir(parents=True, exist_ok=True)
def main():
    spec=read_spec(); points=read_points()
    with np.load(MAP) as data:
        grid=data["log_odds"].copy(); observed=data["observed"].copy()
        width=int(data["width"]); height=int(data["height"])
        assert width==grid.shape[1] and height==grid.shape[0]
        assert width==spec["width"] and height==spec["height"]
    print("[PASS] Map dimensions and metadata")
    p=points[0]; hr,hc=world_to_cell(p["ex"],p["ey"],spec)
    assert observed[hr,hc]
    actual_score={"cell":[hr,hc],"log_odds":float(grid[hr,hc]),"probability":probability(grid[hr,hc])}
    candidates=[]
    for r,c in zip(*np.where(observed)):
        distance=math.hypot(int(r)-hr,int(c)-hc)
        if distance>0: candidates.append((distance,int(r),int(c)))
    assert candidates, "No offset sample available"
    distance,offset_r,offset_c=min(candidates)
    offset_score={"cell":[offset_r,offset_c],"offset_cells":distance,"offset_distance_m":distance*spec["resolution_m"],"log_odds":float(grid[offset_r,offset_c]),"probability":probability(grid[offset_r,offset_c])}
    print("[PASS] Actual hit position scoring")
    print("[PASS] Offset position scoring")
    unknown_cells=np.argwhere(~observed); assert len(unknown_cells)>0
    ur,uc=map(int,unknown_cells[0])
    unknown_result={"cell":[ur,uc],"observed":bool(observed[ur,uc]),"classification":"unknown"}
    assert unknown_result["observed"] is False
    print("[PASS] Unknown cell handling")
    outside_x=spec["origin_x_m"]-spec["resolution_m"]; outside_y=spec["origin_y_m"]
    try:
        world_to_cell(outside_x,outside_y,spec)
        raise AssertionError("Out-of-map coordinate was accepted")
    except ValueError:
        boundary_result={"test":"outside_map_coordinate","result":"REJECTED","status":"PASS"}
    print("[PASS] Out-of-map coordinate rejection")
    result={"task":"Week 5 Task 3 - Additional Validation","metadata_validation":"PASS","actual_hit_position":actual_score,"offset_position":offset_score,"unknown_cell":unknown_result,"boundary_test":boundary_result,"overall":"PASS"}
    output=OUT/"additional_validation.json"
    output.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print("\n===== ADDITIONAL VALIDATION =====")
    print(json.dumps(result,indent=2,ensure_ascii=False))
    print("\nOVERALL: PASS")
    print("Saved:",output)
if __name__=="__main__": main()
```


## scripts/task4_visualization.py

```python
#!/usr/bin/env python3

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "images"
OUT.mkdir(exist_ok=True)

FILES = [
    ROOT / "results/initial/occupancy_grid.npz",
    ROOT / "results/task3/occupancy_grid_005.npz"
]

def load_grid(path):
    with np.load(path) as d:
        return {
            "log_odds": d["log_odds"].copy(),
            "observed": d["observed"].copy(),
            "resolution": float(d["resolution_m"]),
            "ox": float(d["origin_x_m"]),
            "oy": float(d["origin_y_m"]),
            "width": int(d["width"]),
            "height": int(d["height"]),
            "frame": str(d["frame_id"])
        }

def draw(ax, grid, title):
    probability = 1 / (1 + np.exp(-grid["log_odds"]))
    masked = np.ma.masked_where(~grid["observed"], probability)

    extent = [
        grid["ox"],
        grid["ox"] + grid["width"] * grid["resolution"],
        grid["oy"],
        grid["oy"] + grid["height"] * grid["resolution"]
    ]

    ax.set_facecolor("#bdbdbd")

    im = ax.imshow(
        masked,
        origin="lower",
        extent=extent,
        interpolation="nearest",
        cmap="RdYlBu_r",
        vmin=0,
        vmax=1,
        aspect="equal"
    )

    # Vehicle/base_link origin
    ax.scatter(
        [0], [0], marker="*", s=170,
        c="lime", edgecolors="black",
        label="base_link origin", zorder=5
    )

    # Actual lower-left grid origin
    ax.scatter(
        [grid["ox"]], [grid["oy"]],
        marker="s", s=65,
        c="black", label="Grid lower-left origin",
        zorder=5
    )

    ax.set_title(title, fontsize=13, pad=12)
    ax.set_xlabel("X base (m)")
    ax.set_ylabel("Y base (m)")
    ax.legend(loc="upper left", fontsize=8)
    ax.grid(alpha=0.15)

    return im

grids = [load_grid(f) for f in FILES]

# Original map
fig, ax = plt.subplots(figsize=(9, 7))
im = draw(ax, grids[0], "Original Resolution: 0.10 m")
fig.colorbar(im, ax=ax, label="Occupancy Probability")
fig.tight_layout()
fig.savefig(OUT / "06_grid_original.png", dpi=220)
plt.close(fig)

# Fine map
fig, ax = plt.subplots(figsize=(9, 7))
im = draw(ax, grids[1], "Fine Resolution: 0.05 m")
fig.colorbar(im, ax=ax, label="Occupancy Probability")
fig.tight_layout()
fig.savefig(OUT / "07_grid_fine.png", dpi=220)
plt.close(fig)

# Comparison
fig = plt.figure(figsize=(16, 8))
gs = fig.add_gridspec(
    1, 3,
    width_ratios=[1, 1, 0.045],
    left=0.07, right=0.94,
    bottom=0.10, top=0.86,
    wspace=0.24
)

ax1 = fig.add_subplot(gs[0, 0])
ax2 = fig.add_subplot(gs[0, 1])
cax = fig.add_subplot(gs[0, 2])

im = draw(ax1, grids[0], "Original: 0.10 m")
draw(ax2, grids[1], "Fine: 0.05 m")

fig.colorbar(im, cax=cax, label="Occupancy Probability")

fig.suptitle(
    "Week 5 - Occupancy Grid Resolution Comparison",
    fontsize=17,
    y=0.96
)

fig.savefig(
    OUT / "08_resolution_comparison.png",
    dpi=250,
    bbox_inches="tight"
)
plt.close(fig)

print("VISUALIZATION: PASS")
print("Generated 3 figures.")
```


## scripts/run_all.sh

```bash
#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/task1_grid.py
python3 scripts/task2_occupancy.py
python3 scripts/task3_evaluation.py
python3 scripts/task3_validation_extension.py
python3 scripts/task4_visualization.py
```
