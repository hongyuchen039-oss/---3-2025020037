# Week 5 — Occupancy Grid Mapping

**Student:** 陈虹宇  
**Student ID:** 2025020037  
**Group:** 3  
**Frame:** `base_link`

## 1. Input provenance

- `data/points_base.csv`: Week4 output in `base_link`, containing 7 original beam IDs.
- `data/installation.json`: LiDAR installation record.
- `data/Week5任务要求.md`: teacher's original Week5 task brief.
- `data/recording_provenance.md`: raw-recording and Week6 handover notes.

The Week5 scripts consume `points_base.csv`; they do not directly consume a ROS bag. The raw recording is not duplicated in this individual package.

## 2. Environment

Ubuntu 20.04, Python 3, NumPy and Matplotlib. Install dependencies from this directory:

```bash
python3 -m pip install -r requirements.txt
```

## 3. Reproduce all tasks

Run from the `Week5/` directory:

```bash
bash scripts/run_all.sh
```

Or run each stage separately:

```bash
python3 scripts/task1_grid.py
python3 scripts/task2_occupancy.py
python3 scripts/task3_evaluation.py
python3 scripts/task3_validation_extension.py
python3 scripts/task4_visualization.py
```

The combined run log is saved to `results/logs/full_run.log`. Task1 and Task2 regenerate initial outputs; preserve a copy first if you need to retain a previous run.

## 4. Task outputs

- Task1: grid parameters, beam start/end cell pairs, cell-centre errors and boundary tests under `results/initial/`.
- Task2: compressed occupancy grid, metadata, per-cell update log, beam-0 audit, ray summaries and occupancy visualization.
- Task3: independent map reload, occupancy scores, repeated/inverse evidence tests and 0.05 m resolution rebuild under `results/task3/`.
- Additional validation: offset sample, unknown-cell handling and out-of-map rejection under `results/task3/additional_validation.json`.
- Task4: original-resolution, fine-resolution and comparison figures under `images/`.

## 5. Single-variable retest preservation

The baseline 0.10 m map is preserved in `results/retest/before_0.10m/`; the 0.05 m rebuild is preserved in `results/retest/after_0.05m/`. Only resolution changes; source rays and update increments remain the same. Comparison values are in `results/retest/retest_comparison.csv` and `results/task3/task3_summary.json`.

## 6. Reports and source archive

- `team_陈虹宇_week5_draft.md`: draft report.
- `team_陈虹宇_week5_final.md`: final report.
- `Week5_SOURCE_CODE.md`: consolidated source code for the scripts.
- `MANIFEST_SHA256.md`: SHA-256 checksums for package files (excluding the manifest itself).

Figures in the reports use relative paths. See the report for method, results, limitations and interpretation.
