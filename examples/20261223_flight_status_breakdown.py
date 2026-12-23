"""Simple flight status breakdown utility.

This self-contained script takes a small list of flight event records and prints
basic operational counts plus a delay bucket summary. It is intentionally tiny
and dependency-free so it can be used as a lightweight example in the flight
pipeline repository.
"""

from collections import Counter


SAMPLE_EVENTS = [
    {"flight_id": "AA101", "status": "delayed", "delay_minutes": 12},
    {"flight_id": "AA102", "status": "on_time", "delay_minutes": 0},
    {"flight_id": "AA103", "status": "delayed", "delay_minutes": 47},
    {"flight_id": "AA104", "status": "cancelled", "delay_minutes": 0},
    {"flight_id": "AA105", "status": "delayed", "delay_minutes": 125},
]


def delay_bucket(minutes: int) -> str:
    if minutes <= 0:
        return "no_delay"
    if minutes < 15:
        return "1_14"
    if minutes < 60:
        return "15_59"
    return "60_plus"


def summarize(events):
    status_counts = Counter()
    bucket_counts = Counter()

    for event in events:
        status_counts[event["status"]] += 1
        if event["status"] == "delayed":
            bucket_counts[delay_bucket(int(event.get("delay_minutes", 0)))] += 1

    return status_counts, bucket_counts


if __name__ == "__main__":
    status_counts, bucket_counts = summarize(SAMPLE_EVENTS)

    print("Flight status summary")
    print("---------------------")
    for status in sorted(status_counts):
        print(f"{status}: {status_counts[status]}")

    print()
    print("Delay bucket summary")
    print("--------------------")
    for bucket in ["no_delay", "1_14", "15_59", "60_plus"]:
        print(f"{bucket}: {bucket_counts.get(bucket, 0)}")
