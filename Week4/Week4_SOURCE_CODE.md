# Week 4 — Source Code and Data Archive

Generated: 2026-12-24 11:52:51

本文件由 scripts/export_source.py 自动生成。
用于集中审查 Week 4 实验源码、输入数据和计算结果。

## 1. Directory Structure

```text
Week4/
  README.md
  data/installation.json
  data/scan.json
  data/scan_abnormal.json
  results/filter_results.json
  results/independent_check.json
  results/points_base.csv
  results/points_laser.csv
  results/retest_comparison.csv
  results/retest_summary.json
  results/verification.json
  scripts/export_source.py
  scripts/task1_filter.py
  scripts/task1_scan.py
  scripts/task1_wall.py
  scripts/task2_projection.py
  scripts/task3_transform.py
  scripts/task4_retest.py
  scripts/task5_independent_check.py
  images/01_wall_geometry.png
  images/02_laser_projection.png
  images/03_base_rays.png
  images/04_yaw_comparison.png
  images/evidence/01_environment_check.webp
  images/evidence/02_workspace_setup.webp
  images/evidence/03_week4_directory.webp
  images/evidence/04_wall_geometry_run.webp
  images/evidence/05_scan_generation.webp
  images/evidence/06_scan_filtering.webp
  images/evidence/07_laser_projection.webp
  images/evidence/08_base_transform.webp
  images/evidence/09_yaw_retest.webp
  images/evidence/10_project_file_inventory.webp
  images/evidence/11_data_and_csv_inspection.webp
  images/evidence/12_independent_validation.webp
  images/originals/01_wall_geometry_original.webp
  images/originals/02_laser_projection_original.webp
  images/originals/03_base_rays_original.webp
  images/originals/04_yaw_comparison_original.webp
```

## 2. File Inventory and SHA-256

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| `README.md` | 2289 | `0c0fa8ebb7ca874c20973776d6a90bf0d0aca94a5b2dba8b9d10e0dc71fce63e` |
| `data/installation.json` | 140 | `8f5a6462b81a693bd1a5cd9a317dad7553a86446586c4b54e9c95309abdaf13f` |
| `data/scan.json` | 289 | `7f064e06c687624db76f31f27710bdb281d43f669b6ce6fccdbcbae3994e3459` |
| `data/scan_abnormal.json` | 267 | `682528bea1de7e34e52e8de9c5912a42300d525287652091029ef04f281e6493` |
| `results/filter_results.json` | 760 | `23990738bf3a5c93d215d27baf9fae13c7a9afd72fd154cd5dab5c68ad541bf0` |
| `results/independent_check.json` | 5343 | `f3e7b2c2b41165b3bb20c7f23e71c3571f7089389f27afa25091395d9e2dffff` |
| `results/points_base.csv` | 405 | `cea46e3931c284633e9448ceb14d51b9dd9b26821e6c9824bee65aa7ebd02d08` |
| `results/points_laser.csv` | 354 | `24c28594ffa3a4f1cf863d9565178cd157063813444b7ee20736e7ac4e02ba28` |
| `results/retest_comparison.csv` | 363 | `3aa6621e28ac28602deb663ac059eb06b6efe102223f930e03c39b8edbbdf47c` |
| `results/retest_summary.json` | 262 | `1ebd5673fca5fa0ccf008105ba3312c0c5dd18a65336cb92ff66e3e0699ed303` |
| `results/verification.json` | 577 | `ad370fccbf16b56e420ae479b0e8c59b4811bca99c1de6be0bd91c1b2b59d906` |
| `scripts/export_source.py` | 3279 | `848167f571f7c5a49bc6b0e6655239fc01afb0c597469ec865c568176698f40e` |
| `scripts/task1_filter.py` | 1712 | `2930c1abddb43335f30078f24b208e1145da672847fbec432058d52e16e11537` |
| `scripts/task1_scan.py` | 1587 | `4589ee5ec08c16c20a987cf1b56b00cc64f29004060838f97588d32fde555b9d` |
| `scripts/task1_wall.py` | 2074 | `1471b7dbf4c2ecd2c7ff8300c00452df53c418c5ee1fe8030e24f9ff95fa97a9` |
| `scripts/task2_projection.py` | 3316 | `67ad1a805a88e693925cf3faf207a7f41020d013ae4aca9d7e5fade00a50b84a` |
| `scripts/task3_transform.py` | 5956 | `c77df370280ecaa3297cfa86d703eb5b064bb535179af947d40a6806128c5186` |
| `scripts/task4_retest.py` | 4356 | `c556c69420f0236025437f6ff5414a076d1e0a2feb2dea66ae1b38e4ae3e97fe` |
| `scripts/task5_independent_check.py` | 6099 | `e4c37cb5a1a857ee9e289fcfdf950f9963eb5324677d88fb8684256bc7f19938` |

## 3. Source Code and Data

### README.md

```text
# Week 4 — LiDAR Geometry and Base-Frame Projection

本目录按 BIUH Week 04《由激光测距计算车体坐标》任务书整理。

## Directory structure

```text
Week4/
├── scripts/       # 六个核心实验脚本 + 独立验证脚本 + 源码归档工具
├── data/          # 原始扫描、异常扫描副本、雷达安装参数
├── results/       # 过滤记录、两张点表、反算记录、复测和独立验证结果
├── images/
│   ├── 01_wall_geometry.png
│   ├── 02_laser_projection.png
│   ├── 03_base_rays.png
│   ├── 04_yaw_comparison.png
│   ├── evidence/  # Ubuntu 环境、运行过程和验证终端原始截图
│   └── originals/ # 用户提供的四张原始图像
├── team_陈虹宇_week4_draft.md
├── team_陈虹宇_week4_final.md
├── Week4_SOURCE_CODE.md
└── README.md
```

## Environment

- Ubuntu 20.04.6 LTS
- Python 3.8.10
- NumPy 1.17.4
- Matplotlib 3.1.2

The environment versions are recorded in `images/evidence/01_environment_check.webp`.

## Run

From the `Week4/` directory:

```bash
python3 scripts/task1_wall.py
python3 scripts/task1_scan.py
python3 scripts/task1_filter.py
python3 scripts/task2_projection.py
python3 scripts/task3_transform.py
python3 scripts/task4_retest.py
python3 scripts/task5_independent_check.py
python3 scripts/export_source.py
```

The first, fourth, fifth and sixth scripts generate figures. In an interactive desktop session, close each Matplotlib figure window before entering the next command. The scripts use paths relative to the current working directory, so run them from `Week4/`.

## Dependencies

The scripts use Python standard-library modules, NumPy (used by the wall plotting script), and Matplotlib.

```bash
python3 -m pip install numpy matplotlib
```

## Submission notes

- `team_陈虹宇_week4_draft.md` is preserved as the original draft.
- `team_陈虹宇_week4_final.md` is the final report.
- The six task scripts correspond to the assignment workflow; `task5_independent_check.py` is an additional verification script, not a replacement for any required task.
- `Week4_SOURCE_CODE.md` is generated by `scripts/export_source.py` and includes the source/data/results inventory and SHA-256 hashes.
```

### data/installation.json

```json
{
    "parent_frame": "base_link",
    "child_frame": "laser",
    "translation_x_m": 0.2,
    "translation_y_m": 0.1,
    "yaw_deg": 15.0
}
```

### data/scan.json

```json
{
    "frame_id": "laser",
    "angle_min_deg": 0.0,
    "angle_increment_deg": 15.0,
    "range_min_m": 0.1,
    "range_max_m": 3.0,
    "ranges_m": [
        2.0,
        2.070552361,
        2.309401077,
        2.828427125,
        2.309401077,
        2.070552361,
        2.0
    ]
}
```

### data/scan_abnormal.json

```json
{
    "frame_id": "laser",
    "angle_min_deg": 0.0,
    "angle_increment_deg": 15.0,
    "range_min_m": 0.1,
    "range_max_m": 3.0,
    "ranges_m": [
        2.0,
        null,
        2.309401077,
        3.5,
        2.309401077,
        0.05,
        2.0
    ]
}
```

### results/filter_results.json

```json
{
    "original": {
        "valid_beam_ids": [
            0,
            1,
            2,
            3,
            4,
            5,
            6
        ],
        "rejected": []
    },
    "abnormal": {
        "valid_beam_ids": [
            0,
            2,
            4,
            6
        ],
        "rejected": [
            {
                "beam_id": 1,
                "range_m": null,
                "reason": "Missing value"
            },
            {
                "beam_id": 3,
                "range_m": 3.5,
                "reason": "Above maximum range"
            },
            {
                "beam_id": 5,
                "range_m": 0.05,
                "reason": "Below minimum range"
            }
        ]
    }
}
```

### results/independent_check.json

```json
{
    "experiment": "Week 4 Independent LiDAR Geometry Verification",
    "beam_count": 7,
    "installation": {
        "parent_frame": "base_link",
        "child_frame": "laser",
        "translation_x_m": 0.2,
        "translation_y_m": 0.1,
        "yaw_deg": 15.0
    },
    "tolerances": {
        "distance_m": 0.001,
        "direction_deg": 0.001
    },
    "beam_results": [
        {
            "beam_id": 0,
            "origin_error_m": 0.0,
            "laser_projection_error_m": 0.0,
            "transform_error_m": 4.690530284281105e-10,
            "range_error_m": 3.544200488647675e-10,
            "direction_error_deg": 8.801805506664095e-09,
            "passed": true
        },
        {
            "beam_id": 1,
            "origin_error_m": 0.0,
            "laser_projection_error_m": 1.9619649561785713e-10,
            "transform_error_m": 5.467998808863402e-10,
            "range_error_m": 1.759525858346933e-10,
            "direction_error_deg": 1.8787346789395087e-08,
            "passed": true
        },
        {
            "beam_id": 2,
            "origin_error_m": 0.0,
            "laser_projection_error_m": 5.419782253291971e-10,
            "transform_error_m": 4.913179492272297e-10,
            "range_error_m": 7.441820493170326e-10,
            "direction_error_deg": 1.7543186459079152e-08,
            "passed": true
        },
        {
            "beam_id": 3,
            "origin_error_m": 0.0,
            "laser_projection_error_m": 2.5381015622380254e-10,
            "transform_error_m": 4.3152264283982643e-10,
            "range_error_m": 2.5258417579721026e-10,
            "direction_error_deg": 8.741380952415057e-09,
            "passed": true
        },
        {
            "beam_id": 4,
            "origin_error_m": 0.0,
            "laser_projection_error_m": 5.419782253291971e-10,
            "transform_error_m": 4.6366794871748973e-10,
            "range_error_m": 3.885185506646849e-10,
            "direction_error_deg": 1.5223065474856412e-08,
            "passed": true
        },
        {
            "beam_id": 5,
            "origin_error_m": 0.0,
            "laser_projection_error_m": 1.9619649561785713e-10,
            "transform_error_m": 1.9619664617404851e-10,
            "range_error_m": 0.0,
            "direction_error_deg": 0.0,
            "passed": true
        },
        {
            "beam_id": 6,
            "origin_error_m": 0.0,
            "laser_projection_error_m": 1.2246467991473532e-16,
            "transform_error_m": 4.69053052694209e-10,
            "range_error_m": 3.544200488647675e-10,
            "direction_error_deg": 8.801805506664095e-09,
            "passed": true
        }
    ],
    "retest_results": [
        {
            "beam_id": 0,
            "expected_displacement_m": 0.5221047688802063,
            "observed_displacement_m": 0.5221047690660967,
            "error_m": 1.85890414172718e-10,
            "passed": true
        },
        {
            "beam_id": 1,
            "expected_displacement_m": 0.5405226309471352,
            "observed_displacement_m": 0.5405226302021391,
            "error_m": 7.449960648386877e-10,
            "passed": true
        },
        {
            "beam_id": 2,
            "expected_displacement_m": 0.6028746577793922,
            "observed_displacement_m": 0.6028746578593199,
            "error_m": 7.992773110032658e-11,
            "passed": true
        },
        {
            "beam_id": 3,
            "expected_displacement_m": 0.7383676451963157,
            "observed_displacement_m": 0.7383676444690671,
            "error_m": 7.272485946785423e-10,
            "passed": true
        },
        {
            "beam_id": 4,
            "expected_displacement_m": 0.6028746577793922,
            "observed_displacement_m": 0.6028746573455768,
            "error_m": 4.3381542802478634e-10,
            "passed": true
        },
        {
            "beam_id": 5,
            "expected_displacement_m": 0.5405226309471352,
            "observed_displacement_m": 0.5405226310602385,
            "error_m": 1.1310330449987305e-10,
            "passed": true
        },
        {
            "beam_id": 6,
            "expected_displacement_m": 0.5221047688802063,
            "observed_displacement_m": 0.5221047690660967,
            "error_m": 1.85890414172718e-10,
            "passed": true
        }
    ],
    "checks": [
        {
            "check": "Beam count",
            "passed": true,
            "detail": "scan=7, laser=7, base=7"
        },
        {
            "check": "Laser origin",
            "passed": true,
            "detail": "Expected (0.20, 0.10) m"
        },
        {
            "check": "Laser projection",
            "passed": true,
            "detail": "Independent coordinate calculation"
        },
        {
            "check": "Ray length",
            "passed": true,
            "detail": "Tolerance <= 0.001 m"
        },
        {
            "check": "Ray direction",
            "passed": true,
            "detail": "Tolerance <= 0.001 degrees"
        },
        {
            "check": "15-to-30 degree retest",
            "passed": true,
            "detail": "Displacement tolerance <= 0.001 m"
        }
    ],
    "passed_checks": 6,
    "total_checks": 6,
    "overall_passed": true
}
```

### results/points_base.csv

```csv
beam_id,origin_x_m,origin_y_m,hit_x_m,hit_y_m
0,0.200000000,0.100000000,2.131851653,0.617638090
1,0.200000000,0.100000000,1.993150944,1.135276181
2,0.200000000,0.100000000,1.832993162,1.732993161
3,0.200000000,0.100000000,1.614213562,2.549489743
4,0.200000000,0.100000000,0.797716982,2.330710143
5,0.200000000,0.100000000,0.200000000,2.170552361
6,0.200000000,0.100000000,-0.317638090,2.031851653
```

### results/points_laser.csv

```csv
beam_id,angle_deg,range_m,x_laser_m,y_laser_m
0,0.0,2.000000000,2.000000000,0.000000000
1,15.0,2.070552361,2.000000000,0.535898385
2,30.0,2.309401077,2.000000000,1.154700538
3,45.0,2.828427125,2.000000000,2.000000000
4,60.0,2.309401077,1.154700539,2.000000000
5,75.0,2.070552361,0.535898385,2.000000000
6,90.0,2.000000000,0.000000000,2.000000000
```

### results/retest_comparison.csv

```csv
beam_id,x_15_deg,y_15_deg,x_30_deg,y_30_deg
0,2.131851653,0.61763809,1.932050808,1.1
1,1.993150944,1.135276181,1.664101615,1.564101615
2,1.832993162,1.732993161,1.354700539,2.1
3,1.614213562,2.549489743,0.932050808,2.832050808
4,0.797716982,2.330710143,0.200000001,2.409401077
5,0.2,2.170552361,-0.335898385,2.1
6,-0.31763809,2.031851653,-0.8,1.832050808
```

### results/retest_summary.json

```json
{
    "translation_x_m": 0.2,
    "translation_y_m": 0.1,
    "yaw_before_deg": 15,
    "yaw_after_deg": 30,
    "max_error_before_m": 5.467997294808154e-10,
    "max_error_after_m": 6.09699569028752e-10,
    "point_count_before": 7,
    "point_count_after": 7
}
```

### results/verification.json

```json
{
    "laser_beam_ids": [
        0,
        1,
        2,
        3,
        4,
        5,
        6
    ],
    "base_beam_ids": [
        0,
        1,
        2,
        3,
        4,
        5,
        6
    ],
    "row_count": 7,
    "inverse_errors_m": [
        4.690529219888685e-10,
        5.467997294808154e-10,
        4.91318087326061e-10,
        4.315223410824379e-10,
        4.6366810226582784e-10,
        1.9619649561785713e-10,
        4.690529947111829e-10
    ],
    "maximum_error_m": 5.467997294808154e-10,
    "tolerance_m": 0.001,
    "passed": true
}
```

### scripts/export_source.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from pathlib import Path
import hashlib
from datetime import datetime

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "Week4_SOURCE_CODE.md"

INCLUDE_DIRS = ["scripts", "data", "results"]
INCLUDE_ROOT_FILES = ["CMakeLists.txt", "package.xml", "README.md"]

EXTENSIONS = {
    ".py", ".json", ".csv", ".yaml", ".yml",
    ".xml", ".txt", ".sh"
}

def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def read_text(path):
    return path.read_text(encoding="utf-8")

def main():
    files = []

    for folder in INCLUDE_DIRS:
        directory = ROOT / folder
        if directory.exists():
            for path in directory.rglob("*"):
                if path.is_file() and path.suffix.lower() in EXTENSIONS:
                    files.append(path)

    for name in INCLUDE_ROOT_FILES:
        path = ROOT / name
        if path.is_file():
            files.append(path)

    files = sorted(set(files), key=lambda p: str(p.relative_to(ROOT)))

    lines = [
        "# Week 4 — Source Code and Data Archive",
        "",
        f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "",
        "本文件由 scripts/export_source.py 自动生成。",
        "用于集中审查 Week 4 实验源码、输入数据和计算结果。",
        "",
        "## 1. Directory Structure",
        "",
        "```text",
        "Week4/",
    ]

    for path in files:
        lines.append("  " + str(path.relative_to(ROOT)))

    image_dir = ROOT / "images"
    if image_dir.exists():
        for path in sorted(image_dir.rglob("*")):
            if path.is_file():
                lines.append("  " + str(path.relative_to(ROOT)))

    lines += [
        "```",
        "",
        "## 2. File Inventory and SHA-256",
        "",
        "| File | Size (bytes) | SHA-256 |",
        "|---|---:|---|",
    ]

    for path in files:
        lines.append(
            f"| `{path.relative_to(ROOT)}` "
            f"| {path.stat().st_size} "
            f"| `{sha256(path)}` |"
        )

    lines += ["", "## 3. Source Code and Data", ""]

    for path in files:
        relative = path.relative_to(ROOT)
        content = read_text(path)

        if path.suffix == ".py":
            language = "python"
        elif path.suffix == ".json":
            language = "json"
        elif path.suffix == ".csv":
            language = "csv"
        elif path.suffix in (".yaml", ".yml"):
            language = "yaml"
        elif path.suffix == ".xml":
            language = "xml"
        elif path.suffix == ".sh":
            language = "bash"
        else:
            language = "text"

        lines += [
            f"### {relative}",
            "",
            f"```{language}",
            content.rstrip(),
            "```",
            "",
        ]

    OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print("=" * 60)
    print("Week 4 Source Extraction Completed")
    print("=" * 60)
    print("Files extracted:", len(files))
    print("Output:", OUTPUT)
    print("Size:", OUTPUT.stat().st_size, "bytes")

if __name__ == "__main__":
    main()
```

### scripts/task1_filter.py

```python
import json
import math
import copy

with open("data/scan.json", "r") as f:
    original = json.load(f)

abnormal = copy.deepcopy(original)

# Create three abnormal measurements
abnormal["ranges_m"][1] = None
abnormal["ranges_m"][3] = 3.50
abnormal["ranges_m"][5] = 0.05

with open("data/scan_abnormal.json", "w") as f:
    json.dump(abnormal, f, indent=4)

def filter_scan(scan, name):

    valid = []
    rejected = []

    r_min = scan["range_min_m"]
    r_max = scan["range_max_m"]

    print("=" * 50)
    print(name)
    print("=" * 50)

    for i, r in enumerate(scan["ranges_m"]):

        if r is None:
            reason = "Missing value"

        elif not math.isfinite(r):
            reason = "Non-finite value"

        elif r < r_min:
            reason = "Below minimum range"

        elif r > r_max:
            reason = "Above maximum range"

        else:
            valid.append(i)
            print(f"Beam {i}: {r:.6f} m -> VALID")
            continue

        rejected.append({
            "beam_id": i,
            "range_m": r,
            "reason": reason
        })

        print(f"Beam {i}: {r} -> REJECTED ({reason})")

    print("-" * 50)
    print("Valid beam IDs:", valid)
    print("Valid count:", len(valid))
    print("Rejected count:", len(rejected))
    print()

    return {
        "valid_beam_ids": valid,
        "rejected": rejected
    }

results = {
    "original": filter_scan(
        original, "Original Scan"
    ),
    "abnormal": filter_scan(
        abnormal, "Abnormal Scan"
    )
}

with open("results/filter_results.json", "w") as f:
    json.dump(results, f, indent=4)

print("Saved: data/scan_abnormal.json")
print("Saved: results/filter_results.json")
```

### scripts/task1_scan.py

```python
import math
import json

# Wall parameters
a = 2.0
b = 2.0

# LiDAR parameters
angle_min = 0.0
angle_increment = 15.0
beam_count = 7

range_min = 0.10
range_max = 3.00

ranges = []

print("=" * 55)
print("Week 4 - LiDAR Scan Generation")
print("=" * 55)

print("Beam ID | Angle | Range (m) | Hit Wall")
print("-" * 55)

for i in range(beam_count):

    angle_deg = angle_min + i * angle_increment
    theta = math.radians(angle_deg)

    candidates = []

    # Front wall
    if math.cos(theta) > 1e-9:
        candidates.append(
            (a / math.cos(theta), "Front wall")
        )

    # Left wall
    if math.sin(theta) > 1e-9:
        candidates.append(
            (b / math.sin(theta), "Left wall")
        )

    # Nearest intersection
    if candidates:
        distance, wall = min(candidates)

        if len(candidates) == 2:
            if abs(candidates[0][0] -
                   candidates[1][0]) < 1e-9:
                wall = "Corner"

        ranges.append(round(distance, 9))

        print(
            f"{i:7d} | {angle_deg:5.1f} | "
            f"{distance:9.6f} | {wall}"
        )

    else:
        ranges.append(None)
        print(f"{i:7d} | {angle_deg:5.1f} | null")

scan = {
    "frame_id": "laser",
    "angle_min_deg": angle_min,
    "angle_increment_deg": angle_increment,
    "range_min_m": range_min,
    "range_max_m": range_max,
    "ranges_m": ranges
}

with open("data/scan.json", "w") as f:
    json.dump(scan, f, indent=4)

print("-" * 55)
print("Total beams:", beam_count)
print("Saved: data/scan.json")
print("Scan generation completed.")
```

### scripts/task1_wall.py

```python
import matplotlib.pyplot as plt
import numpy as np

a = 2.0
b = 2.0

fig, ax = plt.subplots(figsize=(8, 8))

# Front wall and left wall
ax.plot([a, a], [-0.3, b],
        color='royalblue', linewidth=4,
        label='Front wall: x = 2.00 m')

ax.plot([-0.3, a], [b, b],
        color='seagreen', linewidth=4,
        label='Left wall: y = 2.00 m')

# LiDAR origin
ax.scatter(0, 0, color='red', s=100,
           zorder=5, label='LiDAR origin')

ax.text(0.05, -0.16, 'O (0, 0)', fontsize=12)

# Coordinate axes
ax.annotate('', xy=(2.55, 0), xytext=(0, 0),
            arrowprops=dict(arrowstyle='->',
                            color='black', lw=1.5))

ax.annotate('', xy=(0, 2.55), xytext=(0, 0),
            arrowprops=dict(arrowstyle='->',
                            color='black', lw=1.5))

ax.text(2.1, -0.15, '+X Forward', fontsize=11)
ax.text(0.08, 2.45, '+Y Left', fontsize=11)

# Dimension lines
ax.annotate('', xy=(2, -0.35), xytext=(0, -0.35),
            arrowprops=dict(arrowstyle='<->',
                            color='darkred', lw=1.5))

ax.text(0.70, -0.49, 'a = 2.00 m',
        color='darkred', fontsize=12)

ax.annotate('', xy=(-0.35, 2), xytext=(-0.35, 0),
            arrowprops=dict(arrowstyle='<->',
                            color='darkred', lw=1.5))

ax.text(-0.50, 0.65, 'b = 2.00 m',
        rotation=90, color='darkred', fontsize=12)

# Wall intersection
ax.scatter(a, b, color='black', s=40, zorder=5)
ax.text(2.05, 2.05, '(2, 2)', fontsize=11)

ax.set_xlim(-0.7, 2.8)
ax.set_ylim(-0.7, 2.8)
ax.set_aspect('equal', adjustable='box')

ax.set_xlabel('X (m)')
ax.set_ylabel('Y (m)')
ax.set_title('Week 4 - LiDAR Wall Geometry',
             fontsize=16)

ax.grid(True, linestyle='--', alpha=0.35)
ax.legend(loc='upper right', fontsize=9)

plt.tight_layout()

plt.savefig('images/01_wall_geometry.png',
            dpi=300, bbox_inches='tight')

print('Wall geometry generated successfully.')
print('Front wall: x = 2.00 m')
print('Left wall: y = 2.00 m')
print('LiDAR origin: (0, 0)')
print('Saved: images/01_wall_geometry.png')

plt.show()
```

### scripts/task2_projection.py

```python
import json
import math
import csv
import matplotlib.pyplot as plt

# Read original scan
with open("data/scan.json", "r") as f:
    scan = json.load(f)

a = 2.0
b = 2.0

points = []
errors = []

print("=" * 68)
print("Week 4 - LiDAR Point Projection")
print("=" * 68)
print("ID | Angle | Range(m) | X(m)     | Y(m)     | Error(m)")
print("-" * 68)

for i, r in enumerate(scan["ranges_m"]):

    if r is None or not math.isfinite(r):
        continue

    if not scan["range_min_m"] <= r <= scan["range_max_m"]:
        continue

    angle = (
        scan["angle_min_deg"]
        + i * scan["angle_increment_deg"]
    )

    theta = math.radians(angle)

    x = r * math.cos(theta)
    y = r * math.sin(theta)

    error = min(abs(x - a), abs(y - b))

    errors.append(error)
    points.append([i, angle, r, x, y])

    print(
        f"{i:2d} | {angle:5.1f} | "
        f"{r:8.6f} | {x:8.6f} | "
        f"{y:8.6f} | {error:.9f}"
    )

# Save CSV
with open("results/points_laser.csv",
          "w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow([
        "beam_id",
        "angle_deg",
        "range_m",
        "x_laser_m",
        "y_laser_m"
    ])

    for i, angle, r, x, y in points:
        writer.writerow([
            i,
            angle,
            f"{r:.9f}",
            f"{x:.9f}",
            f"{y:.9f}"
        ])

print("-" * 68)
print("Total valid points:", len(points))
print("Maximum wall error:", f"{max(errors):.12f}", "m")

if max(errors) <= 0.001:
    print("Wall accuracy check: PASSED")
else:
    print("Wall accuracy check: FAILED")

print("Saved: results/points_laser.csv")

# Draw projection
fig, ax = plt.subplots(figsize=(9, 8))

# Walls
ax.plot([a, a], [-0.2, b],
        color="royalblue",
        linewidth=4,
        label="Front wall")

ax.plot([-0.2, a], [b, b],
        color="seagreen",
        linewidth=4,
        label="Left wall")

# Laser beams
for i, angle, r, x, y in points:

    ax.plot([0, x], [0, y],
            color="darkorange",
            linestyle="--",
            linewidth=1.5,
            alpha=0.9)

    ax.scatter(x, y,
               color="crimson",
               s=65,
               zorder=5)

    ax.annotate(
        f"B{i} ({angle:.0f}°)",
        (x, y),
        xytext=(7, 7),
        textcoords="offset points",
        fontsize=10
    )

# LiDAR origin
ax.scatter(0, 0,
           color="black",
           marker="*",
           s=220,
           zorder=6,
           label="LiDAR origin")

ax.text(0.04, -0.13,
        "O (0, 0)", fontsize=11)

# Legend
ax.plot([], [],
        color="darkorange",
        linestyle="--",
        label="Laser beams")

ax.scatter([], [],
           color="crimson",
           label="Hit points")

ax.set_xlim(-0.3, 2.7)
ax.set_ylim(-0.3, 2.7)

ax.set_aspect("equal", adjustable="box")

ax.set_xlabel("X - Forward (m)", fontsize=12)
ax.set_ylabel("Y - Left (m)", fontsize=12)

ax.set_title(
    "Week 4 - LiDAR Scan Projection",
    fontsize=16
)

ax.grid(True, linestyle="--", alpha=0.4)

ax.legend(loc="upper center",
          ncol=3,
          fontsize=9)

plt.tight_layout()

plt.savefig(
    "images/02_laser_projection.png",
    dpi=300,
    bbox_inches="tight"
)

print("Saved: images/02_laser_projection.png")
print("Projection completed successfully.")

plt.show()
```

### scripts/task3_transform.py

```python
import csv
import math
import json
import matplotlib.pyplot as plt

# LiDAR installation parameters
tx = 0.20
ty = 0.10
yaw_deg = 15.0

yaw = math.radians(yaw_deg)

c = math.cos(yaw)
s = math.sin(yaw)

config = {
    "parent_frame": "base_link",
    "child_frame": "laser",
    "translation_x_m": tx,
    "translation_y_m": ty,
    "yaw_deg": yaw_deg
}

with open("data/installation.json", "w") as f:
    json.dump(config, f, indent=4)

# Read laser points
laser_points = []

with open("results/points_laser.csv", "r") as f:
    reader = csv.DictReader(f)

    for row in reader:
        laser_points.append((
            int(row["beam_id"]),
            float(row["x_laser_m"]),
            float(row["y_laser_m"])
        ))

base_points = []

print("=" * 65)
print("Week 4 - Laser to Base Coordinate Transformation")
print("=" * 65)

print("Translation X:", tx, "m")
print("Translation Y:", ty, "m")
print("Yaw angle:", yaw_deg, "degrees")

print("-" * 65)
print("ID | Origin X | Origin Y | Hit X      | Hit Y")
print("-" * 65)

# Forward transformation
for beam_id, x, y in laser_points:

    xb = c*x - s*y + tx
    yb = s*x + c*y + ty

    base_points.append([
        beam_id, tx, ty, xb, yb
    ])

    print(
        f"{beam_id:2d} | {tx:8.4f} | "
        f"{ty:8.4f} | {xb:10.6f} | {yb:10.6f}"
    )

# Save base coordinates
with open("results/points_base.csv",
          "w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow([
        "beam_id",
        "origin_x_m",
        "origin_y_m",
        "hit_x_m",
        "hit_y_m"
    ])

    for i, ox, oy, hx, hy in base_points:
        writer.writerow([
            i,
            f"{ox:.9f}",
            f"{oy:.9f}",
            f"{hx:.9f}",
            f"{hy:.9f}"
        ])

# Read saved CSV for verification
with open("results/points_base.csv", "r") as f:
    saved = list(csv.DictReader(f))

laser_ids = [p[0] for p in laser_points]
base_ids = [int(p["beam_id"]) for p in saved]

print("=" * 65)
print("CSV CONSISTENCY CHECK")
print("=" * 65)

print("Laser point count:", len(laser_points))
print("Base point count:", len(saved))
print("Laser beam IDs:", laser_ids)
print("Base beam IDs:", base_ids)

assert laser_ids == base_ids
assert len(laser_points) == len(saved)

print("Beam ID check: PASSED")
print("Row count check: PASSED")

# Inverse transformation
errors = []

print("=" * 65)
print("INVERSE TRANSFORMATION CHECK")
print("=" * 65)

for original, row in zip(laser_points, saved):

    beam_id, x, y = original

    dx = float(row["hit_x_m"]) - tx
    dy = float(row["hit_y_m"]) - ty

    x_back = c*dx + s*dy
    y_back = -s*dx + c*dy

    error = math.hypot(
        x_back - x,
        y_back - y
    )

    errors.append(error)

    if beam_id == 2:
        print("Selected beam ID:", beam_id)
        print(f"Original X: {x:.9f}")
        print(f"Original Y: {y:.9f}")
        print(f"Recovered X: {x_back:.9f}")
        print(f"Recovered Y: {y_back:.9f}")
        print(f"Error: {error:.12f} m")

print("-" * 65)
print(f"Maximum error: {max(errors):.12f} m")

assert max(errors) <= 0.001

print("Inverse accuracy check: PASSED")
print("Saved: results/points_base.csv")
print("Saved: data/installation.json")

# Save verification results
verification = {
    "laser_beam_ids": laser_ids,
    "base_beam_ids": base_ids,
    "row_count": len(saved),
    "inverse_errors_m": errors,
    "maximum_error_m": max(errors),
    "tolerance_m": 0.001,
    "passed": max(errors) <= 0.001
}

with open("results/verification.json", "w") as f:
    json.dump(verification, f, indent=4)

# Visualization
fig, ax = plt.subplots(figsize=(9, 8))

# Vehicle origin
ax.scatter(
    0, 0, color="black",
    marker="s", s=100,
    label="Vehicle origin",
    zorder=6
)

# LiDAR origin
ax.scatter(
    tx, ty, color="red",
    marker="*", s=240,
    label="LiDAR origin",
    zorder=7
)

# Installation translation
ax.plot(
    [0, tx], [0, ty],
    color="purple",
    linewidth=2
)

# Vehicle coordinate axes
ax.arrow(
    0, 0, 0.8, 0,
    head_width=0.04,
    color="royalblue",
    length_includes_head=True
)

ax.arrow(
    0, 0, 0, 0.8,
    head_width=0.04,
    color="seagreen",
    length_includes_head=True
)

ax.text(0.82, -0.08, "X base", color="royalblue")
ax.text(-0.22, 0.85, "Y base", color="seagreen")

# LiDAR forward direction
ax.arrow(
    tx, ty, 0.8*c, 0.8*s,
    head_width=0.04,
    color="purple",
    length_includes_head=True,
    zorder=5
)

ax.text(0.78, 0.18, "Yaw = 15 deg",
        color="purple")

# Draw rays and hit points
for i, ox, oy, hx, hy in base_points:

    ax.plot(
        [ox, hx], [oy, hy],
        color="darkorange",
        linestyle="--",
        linewidth=1.5
    )

    ax.scatter(
        hx, hy,
        color="crimson",
        s=65,
        zorder=5
    )

    ax.annotate(
        f"B{i}",
        (hx, hy),
        xytext=(6, 6),
        textcoords="offset points",
        fontsize=10
    )

# Transformed walls
def transform(x, y):
    return c*x - s*y + tx, s*x + c*y + ty

front_start = transform(2, 0)
corner = transform(2, 2)
left_end = transform(0, 2)

ax.plot(
    [front_start[0], corner[0]],
    [front_start[1], corner[1]],
    color="royalblue",
    linewidth=3,
    label="Front wall"
)

ax.plot(
    [corner[0], left_end[0]],
    [corner[1], left_end[1]],
    color="seagreen",
    linewidth=3,
    label="Left wall"
)

ax.plot([], [], color="darkorange",
        linestyle="--", label="Laser rays")

ax.set_aspect("equal", adjustable="box")
ax.set_xlim(-0.7, 2.8)
ax.set_ylim(-0.5, 3.1)

ax.set_xlabel("X base (m)")
ax.set_ylabel("Y base (m)")

ax.set_title(
    "Week 4 - LiDAR Rays in Base Frame",
    fontsize=16
)

ax.grid(True, linestyle="--", alpha=0.4)
ax.legend(loc="upper center",
          ncol=3, fontsize=9)

plt.tight_layout()

plt.savefig(
    "images/03_base_rays.png",
    dpi=300,
    bbox_inches="tight"
)

print("Saved: images/03_base_rays.png")
print("Task 3 completed.")

plt.show()
```

### scripts/task4_retest.py

```python
import csv
import math
import json
import matplotlib.pyplot as plt

tx = 0.20
ty = 0.10

points = []

with open("results/points_laser.csv", "r") as f:
    reader = csv.DictReader(f)

    for row in reader:
        points.append((
            int(row["beam_id"]),
            float(row["x_laser_m"]),
            float(row["y_laser_m"])
        ))

def transform_points(angle):

    theta = math.radians(angle)
    c = math.cos(theta)
    s = math.sin(theta)

    result = []
    errors = []

    for i, x, y in points:

        xb = round(c*x - s*y + tx, 9)
        yb = round(s*x + c*y + ty, 9)

        dx = xb - tx
        dy = yb - ty

        xr = c*dx + s*dy
        yr = -s*dx + c*dy

        error = math.hypot(xr-x, yr-y)

        errors.append(error)
        result.append((i, xb, yb))

    return result, max(errors)

before, error_before = transform_points(15)
after, error_after = transform_points(30)

print("=" * 65)
print("Week 4 - LiDAR Installation Retest")
print("=" * 65)

print("Before: Yaw = 15 degrees")
print("After:  Yaw = 30 degrees")
print("Translation: (0.20 m, 0.10 m)")

print("-" * 65)
print("ID | X(15 deg) | Y(15 deg) | X(30 deg) | Y(30 deg)")
print("-" * 65)

for p1, p2 in zip(before, after):

    i, x1, y1 = p1
    _, x2, y2 = p2

    print(
        f"{i:2d} | {x1:9.6f} | "
        f"{y1:9.6f} | {x2:9.6f} | {y2:9.6f}"
    )

print("=" * 65)
print("INVERSE ERROR COMPARISON")
print("=" * 65)

print(f"15 deg maximum error: {error_before:.12f} m")
print(f"30 deg maximum error: {error_after:.12f} m")

print("Valid points before:", len(before))
print("Valid points after:", len(after))

if error_before <= 0.001 and error_after <= 0.001:
    print("Retest accuracy check: PASSED")
else:
    print("Retest accuracy check: FAILED")

with open("results/retest_comparison.csv",
          "w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow([
        "beam_id",
        "x_15_deg",
        "y_15_deg",
        "x_30_deg",
        "y_30_deg"
    ])

    for p1, p2 in zip(before, after):
        writer.writerow([
            p1[0], p1[1], p1[2],
            p2[1], p2[2]
        ])

summary = {
    "translation_x_m": tx,
    "translation_y_m": ty,
    "yaw_before_deg": 15,
    "yaw_after_deg": 30,
    "max_error_before_m": error_before,
    "max_error_after_m": error_after,
    "point_count_before": len(before),
    "point_count_after": len(after)
}

with open("results/retest_summary.json", "w") as f:
    json.dump(summary, f, indent=4)

# Comparison figure
fig, axes = plt.subplots(
    1, 2, figsize=(13, 6)
)

for ax, angle, data in zip(
        axes, [15, 30], [before, after]):

    ax.scatter(
        0, 0,
        color="black",
        marker="s",
        s=80,
        label="Vehicle origin",
        zorder=5
    )

    ax.scatter(
        tx, ty,
        color="red",
        marker="*",
        s=200,
        label="LiDAR origin",
        zorder=6
    )

    for i, x, y in data:

        ax.plot(
            [tx, x], [ty, y],
            color="darkorange",
            linestyle="--",
            linewidth=1.5
        )

        ax.scatter(
            x, y,
            color="crimson",
            s=45,
            zorder=5
        )

        ax.annotate(
            f"B{i}",
            (x, y),
            xytext=(5, 5),
            textcoords="offset points",
            fontsize=9
        )

    ax.plot(
        [data[0][1], data[3][1]],
        [data[0][2], data[3][2]],
        color="royalblue",
        linewidth=3
    )

    ax.plot(
        [data[3][1], data[6][1]],
        [data[3][2], data[6][2]],
        color="seagreen",
        linewidth=3
    )

    ax.set_title(f"Yaw = {angle} degrees",
                 fontsize=14)

    ax.set_xlabel("X base (m)")
    ax.set_ylabel("Y base (m)")

    ax.set_xlim(-1.2, 2.8)
    ax.set_ylim(-0.5, 3.5)

    ax.set_aspect("equal", adjustable="box")
    ax.grid(True, linestyle="--", alpha=0.4)
    ax.legend(loc="upper right", fontsize=9)

fig.suptitle(
    "LiDAR Installation Angle Comparison",
    fontsize=16
)

plt.tight_layout(rect=[0, 0, 1, 0.94])

plt.savefig(
    "images/04_yaw_comparison.png",
    dpi=300,
    bbox_inches="tight"
)

print("Saved: results/retest_comparison.csv")
print("Saved: results/retest_summary.json")
print("Saved: images/04_yaw_comparison.png")
print("Retest completed.")

plt.show()
```

### scripts/task5_independent_check.py

```python
import csv
import json
import math
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_csv(name):
    with open(os.path.join(BASE, name), newline='') as f:
        return list(csv.DictReader(f))

def load_json(name):
    with open(os.path.join(BASE, name)) as f:
        return json.load(f)

scan = load_json("data/scan.json")
install = load_json("data/installation.json")
laser = load_csv("results/points_laser.csv")
base = load_csv("results/points_base.csv")
retest = load_csv("results/retest_comparison.csv")

ranges = scan["ranges_m"]
angles = [
    scan["angle_min_deg"] + i * scan["angle_increment_deg"]
    for i in range(len(ranges))
]

tx = install["translation_x_m"]
ty = install["translation_y_m"]
yaw = math.radians(install["yaw_deg"])

tol = 0.001
angle_tol = 0.001

checks = []
beam_results = []

def record(name, passed, detail):
    checks.append({
        "check": name,
        "passed": bool(passed),
        "detail": detail
    })

print("=" * 65)
print("WEEK 4 - Independent LiDAR Geometry Verification")
print("=" * 65)

# 1. Data consistency
record(
    "Beam count",
    len(ranges) == len(laser) == len(base) == 7,
    f"scan={len(ranges)}, laser={len(laser)}, base={len(base)}"
)

all_length_ok = True
all_direction_ok = True
all_transform_ok = True
all_origin_ok = True

print("\n[1] Independent geometric verification")
print("-" * 65)
print("ID | Length error(m) | Direction error(deg) | Transform error(m)")

for i, r in enumerate(ranges):
    angle_deg = angles[i]
    theta = math.radians(angle_deg)

    laser_row = laser[i]
    base_row = base[i]

    # Original laser-frame coordinates
    lx = float(laser_row["x_laser_m"])
    ly = float(laser_row["y_laser_m"])

    expected_lx = r * math.cos(theta)
    expected_ly = r * math.sin(theta)

    # Independent rigid transformation
    expected_x = tx + math.cos(yaw) * lx - math.sin(yaw) * ly
    expected_y = ty + math.sin(yaw) * lx + math.cos(yaw) * ly

    actual_origin_x = float(base_row["origin_x_m"])
    actual_origin_y = float(base_row["origin_y_m"])
    actual_x = float(base_row["hit_x_m"])
    actual_y = float(base_row["hit_y_m"])

    # Check origin
    origin_error = math.hypot(
        actual_origin_x - tx,
        actual_origin_y - ty
    )

    # Check transformation
    transform_error = math.hypot(
        actual_x - expected_x,
        actual_y - expected_y
    )

    # Check ray length
    dx = actual_x - actual_origin_x
    dy = actual_y - actual_origin_y
    actual_range = math.hypot(dx, dy)
    length_error = abs(actual_range - r)

    # Check ray direction
    actual_direction = math.degrees(math.atan2(dy, dx))
    expected_direction = angle_deg + math.degrees(yaw)

    direction_error = abs(
        (actual_direction - expected_direction + 180) % 360 - 180
    )

    laser_error = math.hypot(
        lx - expected_lx,
        ly - expected_ly
    )

    all_origin_ok &= origin_error <= tol
    all_transform_ok &= transform_error <= tol and laser_error <= tol
    all_length_ok &= length_error <= tol
    all_direction_ok &= direction_error <= angle_tol

    beam_results.append({
        "beam_id": i,
        "origin_error_m": origin_error,
        "laser_projection_error_m": laser_error,
        "transform_error_m": transform_error,
        "range_error_m": length_error,
        "direction_error_deg": direction_error,
        "passed": (
            origin_error <= tol
            and laser_error <= tol
            and transform_error <= tol
            and length_error <= tol
            and direction_error <= angle_tol
        )
    })

    print(
        f"{i:2d} | {length_error:.10f} | "
        f"{direction_error:.10f} | {transform_error:.10f}"
    )

record("Laser origin", all_origin_ok, "Expected (0.20, 0.10) m")
record("Laser projection", all_transform_ok, "Independent coordinate calculation")
record("Ray length", all_length_ok, f"Tolerance <= {tol} m")
record("Ray direction", all_direction_ok, f"Tolerance <= {angle_tol} degrees")

# 2. Independent 15-to-30 degree retest
print("\n[2] Installation angle retest")
print("-" * 65)

old_yaw = 15.0
new_yaw = 30.0
delta = math.radians(new_yaw - old_yaw)

all_retest_ok = True
retest_results = []

for i, r in enumerate(ranges):
    row = retest[i]

    x15 = float(row["x_15_deg"])
    y15 = float(row["y_15_deg"])
    x30 = float(row["x_30_deg"])
    y30 = float(row["y_30_deg"])

    observed = math.hypot(x30 - x15, y30 - y15)
    expected = 2.0 * r * math.sin(abs(delta) / 2.0)
    error = abs(observed - expected)

    passed = error <= tol
    all_retest_ok &= passed

    retest_results.append({
        "beam_id": i,
        "expected_displacement_m": expected,
        "observed_displacement_m": observed,
        "error_m": error,
        "passed": passed
    })

    print(
        f"Beam {i}: expected={expected:.9f} m, "
        f"observed={observed:.9f} m, "
        f"error={error:.10f} m"
    )

record(
    "15-to-30 degree retest",
    all_retest_ok,
    f"Displacement tolerance <= {tol} m"
)

# 3. Save results
passed_count = sum(c["passed"] for c in checks)
overall = passed_count == len(checks) and all(
    item["passed"] for item in beam_results
)

result = {
    "experiment": "Week 4 Independent LiDAR Geometry Verification",
    "beam_count": len(ranges),
    "installation": install,
    "tolerances": {
        "distance_m": tol,
        "direction_deg": angle_tol
    },
    "beam_results": beam_results,
    "retest_results": retest_results,
    "checks": checks,
    "passed_checks": passed_count,
    "total_checks": len(checks),
    "overall_passed": overall
}

output = os.path.join(BASE, "results/independent_check.json")
with open(output, "w") as f:
    json.dump(result, f, indent=4)

print("\n" + "=" * 65)
print("VERIFICATION SUMMARY")
print("=" * 65)

for item in checks:
    print(
        f"[{'PASS' if item['passed'] else 'FAIL'}] "
        f"{item['check']}: {item['detail']}"
    )

print(f"\nPassed checks: {passed_count}/{len(checks)}")
print("Overall:", "PASSED" if overall else "FAILED")
print("Saved:", output)
```

