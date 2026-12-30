#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/task1_grid.py
python3 scripts/task2_occupancy.py
python3 scripts/task3_evaluation.py
python3 scripts/task3_validation_extension.py
python3 scripts/task4_visualization.py
