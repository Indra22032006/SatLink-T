import csv
import os

import matplotlib.pyplot as plt


PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

CSV_FILE = os.path.join(
    PROJECT_ROOT,
    "experiments",
    "summary.csv"
)

GRAPH_FOLDER = os.path.join(
    PROJECT_ROOT,
    "visualization",
    "graphs"
)

os.makedirs(GRAPH_FOLDER, exist_ok=True)


experiments = []
bit_error_rates = []
crc_failures = []
transmission_times = []
statuses = []


with open(CSV_FILE, newline="") as file:

    reader = csv.DictReader(file)

    for row in reader:

        experiments.append(row["Experiment"])

        bit_error_rates.append(
            float(row["Bit Error Rate"])
        )

        crc_failures.append(
            int(row["CRC Failures"])
        )

        transmission_times.append(
            float(row["Transmission Time (s)"])
        )

        statuses.append(
            1 if row["Status"] == "PASS" else 0
        )


# --------------------------------------------------
# Graph 1
# CRC Failures by Experiment
# --------------------------------------------------

plt.figure(figsize=(8, 5))

plt.bar(
    experiments,
    crc_failures
)

plt.title("CRC Failures by Experiment")

plt.xlabel("Experiment")

plt.ylabel("CRC Failures")

plt.tight_layout()

plt.savefig(
    os.path.join(
        GRAPH_FOLDER,
        "crc_failures.png"
    )
)

plt.close()


# --------------------------------------------------
# Graph 2
# Transmission Time
# --------------------------------------------------

plt.figure(figsize=(8, 5))

plt.plot(
    experiments,
    transmission_times,
    marker="o"
)

plt.title("Transmission Time")

plt.xlabel("Experiment")

plt.ylabel("Time (seconds)")

plt.tight_layout()

plt.savefig(
    os.path.join(
        GRAPH_FOLDER,
        "transmission_time.png"
    )
)

plt.close()


# --------------------------------------------------
# Graph 3
# CRC vs Bit Error Rate
# --------------------------------------------------

plt.figure(figsize=(8, 5))

plt.plot(
    bit_error_rates,
    crc_failures,
    marker="o"
)

plt.title("CRC Failures vs Bit Error Rate")

plt.xlabel("Bit Error Rate")

plt.ylabel("CRC Failures")

plt.grid(True)

plt.tight_layout()

plt.savefig(
    os.path.join(
        GRAPH_FOLDER,
        "crc_vs_bit_error.png"
    )
)

plt.close()


# --------------------------------------------------
# Graph 4
# PASS / FAIL
# --------------------------------------------------

pass_count = statuses.count(1)

fail_count = statuses.count(0)

plt.figure(figsize=(6, 5))

plt.bar(
    ["PASS", "FAIL"],
    [pass_count, fail_count]
)

plt.title("Experiment Results")

plt.ylabel("Count")

plt.tight_layout()

plt.savefig(
    os.path.join(
        GRAPH_FOLDER,
        "pass_fail.png"
    )
)

plt.close()


print("=" * 50)
print("Graphs Generated Successfully!")
print("=" * 50)

print()

print("Saved to:")

print(GRAPH_FOLDER)