from __future__ import annotations

"""Delay spike detector for flight events.

This small, dependency-free example scans a list of flight event dictionaries
and flags flights whose delay minutes exceed a configurable threshold. It also
summarizes the number of spikes by route.
"""

from collections import Counter
from typing import Iterable, Mapping, Any


Event = Mapping[str, Any]


def detect_delay_spikes(events: Iterable[Event], threshold_minutes: int = 45) -> dict:
    """Return a summary of flights whose delay exceeds threshold_minutes."""
    spikes = []
    by_route = Counter()

    for event in events:
        delay = int(event.get("delay_minutes", 0) or 0)
        if delay > threshold_minutes:
            flight_id = str(event.get("flight_id", "unknown"))
            route = str(event.get("route", "unknown"))
            spikes.append(
                {
                    "flight_id": flight_id,
                    "route": route,
                    "delay_minutes": delay,
                }
            )
            by_route[route] += 1

    return {
        "threshold_minutes": threshold_minutes,
        "spike_count": len(spikes),
        "spikes": spikes,
        "spikes_by_route": dict(by_route),
    }


if __name__ == "__main__":
    sample_events = [
        {"flight_id": "AA101", "route": "JFK-LAX", "delay_minutes": 12},
        {"flight_id": "DL202", "route": "ATL-ORD", "delay_minutes": 55},
        {"flight_id": "UA303", "route": "JFK-LAX", "delay_minutes": 78},
        {"flight_id": "SW404", "route": "DAL-HOU", "delay_minutes": 30},
    ]

    report = detect_delay_spikes(sample_events, threshold_minutes=45)
    print(report)
