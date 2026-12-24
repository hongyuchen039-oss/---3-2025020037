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
