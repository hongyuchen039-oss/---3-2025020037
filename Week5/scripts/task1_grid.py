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

