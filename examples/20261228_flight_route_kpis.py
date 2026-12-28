"""Compute simple route-level flight KPIs from event records.

This small, dependency-free utility groups flight events by route and reports:
- total events
- delayed events
- on-time events
- average delay minutes for delayed flights

Input is a list of dictionaries, so the script can be reused in tests,
examples, or lightweight pipeline demos.
"""

from __future__ import annotations

from collections import defaultdict
from typing import Dict, Iterable, List, Mapping, Any


Event = Mapping[str, Any]


def _to_minutes(value: Any) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def route_kpis(events: Iterable[Event]) -> Dict[str, Dict[str, float]]:
    grouped = defaultdict(lambda: {"total": 0, "delayed": 0, "on_time": 0, "delay_sum": 0.0})

    for event in events:
        origin = str(event.get("origin", "UNK"))
        destination = str(event.get("destination", "UNK"))
        route = f"{origin}-{destination}"
        delay_minutes = _to_minutes(event.get("delay_minutes", 0))
        is_delayed = delay_minutes > 0

        stats = grouped[route]
        stats["total"] += 1
        if is_delayed:
            stats["delayed"] += 1
            stats["delay_sum"] += delay_minutes
        else:
            stats["on_time"] += 1

    result: Dict[str, Dict[str, float]] = {}
    for route, stats in grouped.items():
        delayed = stats["delayed"]
        avg_delay = stats["delay_sum"] / delayed if delayed else 0.0
        result[route] = {
            "total": float(stats["total"]),
            "delayed": float(stats["delayed"]),
            "on_time": float(stats["on_time"]),
            "avg_delay_minutes": round(avg_delay, 2),
        }
    return result


if __name__ == "__main__":
    sample_events: List[Dict[str, Any]] = [
        {"origin": "JFK", "destination": "LAX", "delay_minutes": 12},
        {"origin": "JFK", "destination": "LAX", "delay_minutes": 0},
        {"origin": "SFO", "destination": "SEA", "delay_minutes": 7},
        {"origin": "SFO", "destination": "SEA", "delay_minutes": 18},
        {"origin": "JFK", "destination": "ORD", "delay_minutes": 0},
    ]

    for route, metrics in sorted(route_kpis(sample_events).items()):
        print(route, metrics)
