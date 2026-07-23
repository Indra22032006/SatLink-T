import csv
import os
import sys

# --------------------------------------------------
# Add project root to Python's module search path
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

CSV_FILE = os.path.join(
    PROJECT_ROOT,
    "experiments",
    "summary.csv"
)

EXPERIMENTS = [

    {
        "name": "Ideal Channel",
        "packet_loss_rate": 0.0,
        "bit_error_rate": 0.0,
        "burst_error_rate": 0.0,
        "burst_length": 8
    },

    {
        "name": "Low Bit Errors",
        "packet_loss_rate": 0.0,
        "bit_error_rate": 0.0005,
        "burst_error_rate": 0.0,
        "burst_length": 8
    },

    {
        "name": "Medium Bit Errors",
        "packet_loss_rate": 0.0,
        "bit_error_rate": 0.001,
        "burst_error_rate": 0.0,
        "burst_length": 8
    },

    {
        "name": "High Bit Errors",
        "packet_loss_rate": 0.0,
        "bit_error_rate": 0.005,
        "burst_error_rate": 0.0,
        "burst_length": 8
    },

    {
        "name": "Burst Errors",
        "packet_loss_rate": 0.0,
        "bit_error_rate": 0.0,
        "burst_error_rate": 0.20,
        "burst_length": 8
    }

]


def initialize_csv():

    os.makedirs(
        os.path.dirname(CSV_FILE),
        exist_ok=True
    )

    if not os.path.exists(CSV_FILE):

        with open(
            CSV_FILE,
            "w",
            newline=""
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Experiment",
                "Packet Loss Rate",
                "Bit Error Rate",
                "Burst Error Rate",
                "Burst Length",
                "Packets Sent",
                "Packets Received",
                "Packets Lost",
                "CRC Failures",
                "Status",
                "Transmission Time (s)"
            ])


def append_result(name, report):

    with open(
        CSV_FILE,
        "a",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([

            name,

            report["packet_loss_rate"],

            report["bit_error_rate"],

            report["burst_error_rate"],

            report["burst_length"],

            report["packets_sent"],

            report["packets_received"],

            report["packets_lost"],

            report["crc_failures"],

            report["status"],

            round(
                report["transmission_time"],
                6
            )

        ])


def main():

    initialize_csv()

    total = len(EXPERIMENTS)

    print("=" * 60)
    print("SatLink-T Experiment Runner")
    print("=" * 60)

    for i, experiment in enumerate(
        EXPERIMENTS,
        start=1
    ):

        print(f"\nRunning Experiment {i}/{total}")
        print(f"Profile : {experiment['name']}")

        report = run_simulation(

            packet_loss_rate=experiment[
                "packet_loss_rate"
            ],

            bit_error_rate=experiment[
                "bit_error_rate"
            ],

            burst_error_rate=experiment[
                "burst_error_rate"
            ],

            burst_length=experiment[
                "burst_length"
            ]

        )

        append_result(
            experiment["name"],
            report
        )

        print(
            f"Completed : {experiment['name']}"
        )

    print("\n" + "=" * 60)
    print("All experiments completed.")
    print(f"Summary saved to:\n{CSV_FILE}")
    print("=" * 60)


if __name__ == "__main__":
    main()