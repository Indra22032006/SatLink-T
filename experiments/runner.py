import csv
import os
import sys

# --------------------------------------------------
# Add Project Root
# --------------------------------------------------

PROJECT_ROOT = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

# --------------------------------------------------

from simulation import run_simulation
from experiments.analyzer import calculate_statistics

CSV_FILE = os.path.join(
    PROJECT_ROOT,
    "experiments",
    "statistics.csv"
)

TRIALS = 20

EXPERIMENTS = [

    "CLEAR",

    "NOISY",

    "BURST",

    "STORM",

    "SPACE_WEATHER"

]


def initialize_csv():

    os.makedirs(
        os.path.dirname(CSV_FILE),
        exist_ok=True
    )

    with open(
        CSV_FILE,
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([

            "Profile",

            "Trials",

            "Average CRC",

            "Minimum CRC",

            "Maximum CRC",

            "CRC Std Dev",

            "Average Time (s)",

            "Average Packets Lost",

            "Success Rate (%)"

        ])


def append_statistics(profile, stats):

    with open(
        CSV_FILE,
        "a",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([

            profile,

            stats["runs"],

            round(
                stats["average_crc"],
                2
            ),

            stats["minimum_crc"],

            stats["maximum_crc"],

            round(
                stats["std_crc"],
                2
            ),

            round(
                stats["average_time"],
                6
            ),

            round(
                stats["average_packets_lost"],
                2
            ),

            round(
                stats["success_rate"],
                2
            )

        ])


def main():

    initialize_csv()

    total_profiles = len(EXPERIMENTS)

    print("=" * 60)
    print("SatLink-T Statistical Experiment Runner")
    print("=" * 60)

    for profile_number, profile in enumerate(
        EXPERIMENTS,
        start=1
    ):

        print("\n" + "=" * 60)
        print(
            f"Profile {profile_number}/{total_profiles}"
        )
        print(profile)
        print("=" * 60)

        results = []

        for trial in range(
            1,
            TRIALS + 1
        ):

            print(
                f"\nTrial {trial}/{TRIALS}"
            )

            report = run_simulation(
                profile=profile
            )

            results.append(report)

        stats = calculate_statistics(
            results
        )

        append_statistics(
            profile,
            stats
        )

        print("\nSummary")

        print(
            f"Average CRC      : {stats['average_crc']:.2f}"
        )

        print(
            f"Minimum CRC      : {stats['minimum_crc']}"
        )

        print(
            f"Maximum CRC      : {stats['maximum_crc']}"
        )

        print(
            f"CRC Std Dev      : {stats['std_crc']:.2f}"
        )

        print(
            f"Success Rate     : {stats['success_rate']:.2f}%"
        )

    print("\n" + "=" * 60)

    print("All Statistical Experiments Complete")

    print(f"\nResults saved to:\n{CSV_FILE}")

    print("=" * 60)


if __name__ == "__main__":
    main()