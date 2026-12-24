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
