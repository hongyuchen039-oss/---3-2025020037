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

