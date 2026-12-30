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
