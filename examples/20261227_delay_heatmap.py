from collections import defaultdict
from typing import Dict, Iterable, List, Tuple


Event = Dict[str, object]


def delay_bucket(minutes: int) -> str:
    if minutes <= 0:
        return "on_time"
    if minutes <= 15:
        return "short"
    if minutes <= 60:
        return "moderate"
    return "severe"


def summarize_heatmap(events: Iterable[Event]) -> Dict[Tuple[str, str], int]:
    counts: Dict[Tuple[str, str], int] = defaultdict(int)
    for event in events:
        route = str(event.get("route", "UNKNOWN"))
        delay = int(event.get("delay_minutes", 0) or 0)
        counts[(route, delay_bucket(delay))] += 1
    return dict(counts)


if __name__ == "__main__":
    sample_events: List[Event] = [
        {"route": "JFK-LAX", "delay_minutes": 0},
        {"route": "JFK-LAX", "delay_minutes": 12},
        {"route": "JFK-LAX", "delay_minutes": 48},
        {"route": "SFO-SEA", "delay_minutes": 6},
        {"route": "SFO-SEA", "delay_minutes": 75},
        {"route": "ORD-ATL", "delay_minutes": 20},
    ]

    summary = summarize_heatmap(sample_events)
    for (route, bucket), count in sorted(summary.items()):
        print(f"{route},{bucket},{count}")
