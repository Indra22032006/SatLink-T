from channel.packet_loss import simulate_packet_loss
from channel.bit_errors import simulate_bit_errors
from channel.burst_errors import simulate_burst_errors


def transmit_through_channel(
    packets,
    packet_loss_rate,
    bit_error_rate,
    burst_error_rate,
    burst_length
):
    """
    Simulates transmission through the communication channel.
    """

    packets = simulate_packet_loss(
        packets,
        packet_loss_rate
    )

    packets = simulate_bit_errors(
        packets,
        bit_error_rate
    )

    packets = simulate_burst_errors(
        packets,
        burst_error_rate,
        burst_length
    )

    return packets