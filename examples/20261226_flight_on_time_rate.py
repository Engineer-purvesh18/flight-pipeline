#!/usr/bin/env python3
"""Compute a simple on-time performance summary for flight events.

This dependency-free example groups a small list of flight events and reports
how many arrived or departed on time versus delayed.
"""

from __future__ import annotations

from collections import Counter
from typing import Iterable, Mapping


FLIGHT_EVENTS = [
    {"flight_id": "FL100", "status": "departed", "delay_minutes": 0},
    {"flight_id": "FL101", "status": "arrived", "delay_minutes": 12},
    {"flight_id": "FL102", "status": "departed", "delay_minutes": 5},
    {"flight_id": "FL103", "status": "arrived", "delay_minutes": 0},
    {"flight_id": "FL104", "status": "arrived", "delay_minutes": 35},
]


def summarize_on_time_rate(events: Iterable[Mapping[str, object]], on_time_threshold: int = 0) -> dict:
    counts = Counter()
    for event in events:
        delay = int(event.get("delay_minutes", 0))
        status = str(event.get("status", "unknown"))
        counts["total"] += 1
        counts[f"status_{status}"] += 1
        if delay <= on_time_threshold:
            counts["on_time"] += 1
        else:
            counts["delayed"] += 1

    total = counts["total"] or 1
    return {
        "total": counts["total"],
        "on_time": counts["on_time"],
        "delayed": counts["delayed"],
        "on_time_rate": round(counts["on_time"] / total, 3),
        "delayed_rate": round(counts["delayed"] / total, 3),
        "status_counts": {
            key.replace("status_", ""): value
            for key, value in counts.items()
            if key.startswith("status_")
        },
    }


if __name__ == "__main__":
    summary = summarize_on_time_rate(FLIGHT_EVENTS)
    print("Flight on-time performance summary")
    for key, value in summary.items():
        print(f"{key}: {value}")
