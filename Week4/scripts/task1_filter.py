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
