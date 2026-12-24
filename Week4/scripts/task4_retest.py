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
