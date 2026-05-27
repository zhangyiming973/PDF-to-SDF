import argparse
import csv
import random


PARAMETER_RANGES = [
    ("angle_web_deg", 2.8, 4.0),
    ("r_bore2_mm", 120.0, 130.0),
    ("r_outer2_mm", 320.0, 335.0),
    ("r_trans_bore_web_mm", 80.0, 100.0),
    ("z_min", 7.0, 10.0),
]


def latin_hypercube_samples(count, seed):
    rng = random.Random(seed)
    columns = []

    for _, low, high in PARAMETER_RANGES:
        fractions = [(i + 0.5) / float(count) for i in range(count)]
        rng.shuffle(fractions)
        values = [low + fraction * (high - low) for fraction in fractions]
        columns.append(values)

    rows = []
    for i in range(count):
        row = {"id": "sample_{:03d}".format(i + 1)}
        for (name, _, _), values in zip(PARAMETER_RANGES, columns):
            row[name] = "{:.6g}".format(values[i])
        rows.append(row)

    return rows


def write_csv(path, rows):
    fieldnames = ["id"] + [name for name, _, _ in PARAMETER_RANGES]
    with open(path, "w", newline="") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(
        description="Generate a deterministic Latin hypercube design CSV."
    )
    parser.add_argument("--count", type=int, default=150)
    parser.add_argument("--output", default="design_150.csv")
    parser.add_argument("--seed", type=int, default=20260525)
    args = parser.parse_args()

    if args.count <= 0:
        raise ValueError("--count must be positive")

    rows = latin_hypercube_samples(args.count, args.seed)
    write_csv(args.output, rows)
    print("Wrote {} rows to {}".format(len(rows), args.output))


if __name__ == "__main__":
    main()
