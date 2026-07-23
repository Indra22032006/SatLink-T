import os
from datetime import datetime


def generate_report(
    packets_sent: int,
    packets_received: int,
    crc_failures: int,
    transmission_time: float,
    integrity: bool
):
    """
    Generates a transmission report and saves it to the results folder.
    """

    packets_lost = packets_sent - packets_received

    if packets_sent > 0:
        loss_percentage = (packets_lost / packets_sent) * 100
    else:
        loss_percentage = 0

    report = f"""
==================================================
SatLink-T Transmission Report
==================================================

Date & Time        : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

Transmission Time  : {transmission_time:.4f} seconds

Packets Sent       : {packets_sent}
Packets Received   : {packets_received}
Packets Lost       : {packets_lost}
Packet Loss (%)    : {loss_percentage:.2f}%

CRC Failures       : {crc_failures}

Integrity          : {"PASS" if integrity else "FAIL"}

==================================================
"""

    print(report)

    os.makedirs("results", exist_ok=True)

    filename = datetime.now().strftime(
        "results/experiment_%Y%m%d_%H%M%S.txt"
    )

    with open(filename, "w") as file:
        file.write(report)

    print(f"Report saved to: {filename}")