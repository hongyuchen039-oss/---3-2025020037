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
