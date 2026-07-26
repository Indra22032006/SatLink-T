from transmitter.transmitter import transmit
from receiver.receiver import validate_packets
from receiver.reassembler import reassemble
from channel.channel import transmit_through_channel
from metrics.report import generate_report

from config.config import (
    PACKET_LOSS_RATE,
    BIT_ERROR_RATE,
    BURST_ERROR_RATE,
    BURST_LENGTH
)

from config.channel_profiles import CHANNEL_PROFILES

import hashlib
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


def run_simulation(
    input_file="images/Red_Circle(small).svg.webp",
    output_file="output/reconstructed.webp",
    profile=None,
    packet_loss_rate=None,
    bit_error_rate=None,
    burst_error_rate=None,
    burst_length=None
):
    """
    Runs one complete communication simulation.

    A channel profile may be supplied.

    If no profile is supplied,
    configuration values are used.

    Individual parameters may still be
    overridden manually.
    """

    # --------------------------------------------------
    # LOAD CHANNEL PROFILE
    # --------------------------------------------------

    if profile is not None:

        if profile not in CHANNEL_PROFILES:

            raise ValueError(
                f"Unknown Channel Profile: {profile}"
            )

        settings = CHANNEL_PROFILES[profile]

        packet_loss_rate = settings["packet_loss_rate"]
        bit_error_rate = settings["bit_error_rate"]
        burst_error_rate = settings["burst_error_rate"]
        burst_length = settings["burst_length"]

    # --------------------------------------------------
    # FALL BACK TO CONFIG VALUES
    # --------------------------------------------------

    if packet_loss_rate is None:
        packet_loss_rate = PACKET_LOSS_RATE

    if bit_error_rate is None:
        bit_error_rate = BIT_ERROR_RATE

    if burst_error_rate is None:
        burst_error_rate = BURST_ERROR_RATE

    if burst_length is None:
        burst_length = BURST_LENGTH

    # --------------------------------------------------

    print("=" * 50)
    print("SatLink-T Transmission Report")
    print("=" * 50)

    if profile is not None:
        print(f"Channel Profile : {profile}")
        print("=" * 50)

    # --------------------------------------------------
    # TIMER
    # --------------------------------------------------

    start_time = time.perf_counter()

    # --------------------------------------------------
    # TRANSMITTER
    # --------------------------------------------------

    packets = transmit(input_file)

    # --------------------------------------------------
    # CHANNEL
    # --------------------------------------------------

    received_packets = transmit_through_channel(
        packets,
        packet_loss_rate,
        bit_error_rate,
        burst_error_rate,
        burst_length
    )

    # --------------------------------------------------
    # RECEIVER
    # --------------------------------------------------

    valid, packets_received, crc_failures = validate_packets(
        received_packets
    )

    transmission_time = (
        time.perf_counter() - start_time
    )

    integrity = False

    # --------------------------------------------------
    # REASSEMBLY
    # --------------------------------------------------

    if valid:

        reassemble(
            received_packets,
            output_file
        )

        original_hash = sha256(input_file)
        reconstructed_hash = sha256(output_file)

        integrity = (
            original_hash ==
            reconstructed_hash
        )

        print("\nSHA-256 Verification")
        print(f"Original      : {original_hash}")
        print(f"Reconstructed : {reconstructed_hash}")

        if integrity:
            print("\nSUCCESS : Files are identical.")
        else:
            print("\nWARNING : File corruption detected.")

    else:

        print("\nReassembly aborted.")

    # --------------------------------------------------
    # REPORT
    # --------------------------------------------------

    generate_report(
        packets_sent=len(packets),
        packets_received=packets_received,
        crc_failures=crc_failures,
        transmission_time=transmission_time,
        integrity=integrity
    )

    # --------------------------------------------------
    # RETURN RESULTS
    # --------------------------------------------------

    return {

        "profile": profile,

        "packets_sent": len(packets),

        "packets_received": packets_received,

        "packets_lost": (
            len(packets) - packets_received
        ),

        "packet_loss_rate": packet_loss_rate,

        "bit_error_rate": bit_error_rate,

        "burst_error_rate": burst_error_rate,

        "burst_length": burst_length,

        "crc_failures": crc_failures,

        "integrity": integrity,

        "status": (
            "PASS"
            if integrity
            else "FAIL"
        ),

        "transmission_time": transmission_time

    }