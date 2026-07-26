from statistics import mean
from statistics import stdev


def calculate_statistics(results):
    """
    Calculates statistical information
    from multiple simulation runs.

    Parameters
    ----------
    results : list[dict]

        List of dictionaries returned
        by run_simulation()

    Returns
    -------
    dict
    """

    crc_values = [
        result["crc_failures"]
        for result in results
    ]

    transmission_times = [
        result["transmission_time"]
        for result in results
    ]

    packets_lost = [
        result["packets_lost"]
        for result in results
    ]

    success_count = sum(
        1
        for result in results
        if result["status"] == "PASS"
    )

    total_runs = len(results)

    statistics = {

        "runs": total_runs,

        "average_crc": mean(crc_values),

        "minimum_crc": min(crc_values),

        "maximum_crc": max(crc_values),

        "std_crc": (
            stdev(crc_values)
            if total_runs > 1
            else 0
        ),

        "average_time": mean(
            transmission_times
        ),

        "average_packets_lost": mean(
            packets_lost
        ),

        "success_rate": (
            success_count /
            total_runs
        ) * 100

    }

    return statistics