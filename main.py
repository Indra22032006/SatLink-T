from transmitter.transmitter import transmit
from receiver.receiver import validate_packets
from receiver.reassembler import reassemble
from channel.channel import transmit_through_channel
from metrics.report import generate_report

import hashlib
import os
import time


def sha256(file_path: str):
    """
    Returns the SHA-256 hash of a file.
    """

    hasher = hashlib.sha256()

    with open(file_path, "rb") as file:
        while chunk := file.read(4096):
            hasher.update(chunk)

    return hasher.hexdigest()


def main():

    input_file = "images/Red_Circle(small).svg.webp"
    output_file = "output/reconstructed.webp"

    print("=" * 50)
    print("SatLink-T Transmission Report")
    print("=" * 50)

    # ---------------- TIMER ----------------

    start_time = time.perf_counter()

    # ---------------- TRANSMITTER ----------------

    packets = transmit(input_file)

    # ---------------- CHANNEL ----------------

    received_packets = transmit_through_channel(packets)

    # ---------------- RECEIVER ----------------

    valid, packets_received, crc_failures = validate_packets(
        received_packets
    )

    transmission_time = time.perf_counter() - start_time

    # ---------------- REASSEMBLY ----------------

    if valid:

        reassemble(received_packets, output_file)

        original_hash = sha256(input_file)
        reconstructed_hash = sha256(output_file)

        integrity = (original_hash == reconstructed_hash)

        print("\nSHA-256 Verification")
        print(f"Original      : {original_hash}")
        print(f"Reconstructed : {reconstructed_hash}")

        if integrity:
            print("\nSUCCESS : Files are identical.")
        else:
            print("\nWARNING : File corruption detected.")

    else:

        integrity = False

        print("\nReassembly aborted.")

    # ---------------- METRICS REPORT ----------------

    generate_report(
        packets_sent=len(packets),
        packets_received=packets_received,
        crc_failures=crc_failures,
        transmission_time=transmission_time,
        integrity=integrity
    )


if __name__ == "__main__":
    main()