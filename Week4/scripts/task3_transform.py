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
