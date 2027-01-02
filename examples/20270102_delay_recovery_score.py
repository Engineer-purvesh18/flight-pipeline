from collections import Counter
from dataclasses import dataclass
from typing import Iterable, List, Dict, Any


@dataclass(frozen=True)
class FlightEvent:
    flight_id: str
    route: str
    delay_minutes: int
    status: str


DELAY_BUCKETS = (
    (0, "on_time"),
    (15, "minor_delay"),
    (60, "moderate_delay"),
    (10**9, "severe_delay"),
)


def delay_bucket(delay_minutes: int) -> str:
    for limit, bucket in DELAY_BUCKETS:
        if delay_minutes <= limit:
            return bucket
    return "severe_delay"


def recovery_score(delay_minutes: int) -> int:
    """Simple 0-100 score that decreases as delay increases."""
    score = 100 - max(0, delay_minutes)
    return max(0, score)


def summarize(events: Iterable[FlightEvent]) -> Dict[str, Any]:
    events = list(events)
    total = len(events)
    bucket_counts = Counter(delay_bucket(e.delay_minutes) for e in events)
    avg_recovery_score = round(
        sum(recovery_score(e.delay_minutes) for e in events) / total, 2
    ) if total else 0.0

    return {
        "total_events": total,
        "bucket_counts": dict(sorted(bucket_counts.items())),
        "average_recovery_score": avg_recovery_score,
        "delayed_share": round(
            sum(1 for e in events if e.delay_minutes > 0) / total, 3
        ) if total else 0.0,
    }


if __name__ == "__main__":
    sample_events: List[FlightEvent] = [
        FlightEvent("AA101", "JFK-LAX", 0, "on_time"),
        FlightEvent("AA102", "JFK-LAX", 8, "delayed"),
        FlightEvent("UA203", "SFO-ORD", 22, "delayed"),
        FlightEvent("DL404", "ATL-BOS", 75, "delayed"),
        FlightEvent("SW505", "DAL-HOU", 3, "delayed"),
    ]

    report = summarize(sample_events)
    print("Delay Recovery Score Summary")
    print(f"Total events: {report['total_events']}")
    print(f"Bucket counts: {report['bucket_counts']}")
    print(f"Average recovery score: {report['average_recovery_score']}")
    print(f"Delayed share: {report['delayed_share']}")
