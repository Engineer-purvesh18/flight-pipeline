#!/usr/bin/env python3
"""Summarize flight statuses by route.

This small dependency-free utility groups flight events by route and prints:
- total flights per route
- delayed flight count per route
- on-time rate per route

It is intentionally lightweight so it can be used as a simple example in the
flight operations pipeline repository.
"""

from collections import defaultdict


def build_sample_events():
    return [
        {"flight_id": "AA101", "route": "JFK-LAX", "status": "delayed"},
        {"flight_id": "AA102", "route": "JFK-LAX", "status": "on_time"},
        {"flight_id": "DL201", "route": "ATL-ORD", "status": "on_time"},
        {"flight_id": "DL202", "route": "ATL-ORD", "status": "delayed"},
        {"flight_id": "UA301", "route": "SFO-SEA", "status": "on_time"},
    ]


def summarize_by_route(events):
    stats = defaultdict(lambda: {"total": 0, "delayed": 0})
    for event in events:
        route = event.get("route", "UNKNOWN")
        status = event.get("status", "unknown")
        stats[route]["total"] += 1
        if status == "delayed":
            stats[route]["delayed"] += 1
    return stats


def main():
    events = build_sample_events()
    stats = summarize_by_route(events)

    print("Route Flight Status Rollup")
    print("==========================")
    for route in sorted(stats):
        total = stats[route]["total"]
        delayed = stats[route]["delayed"]
        on_time = total - delayed
        rate = (on_time / total) if total else 0.0
        print(f"{route}: total={total}, delayed={delayed}, on_time_rate={rate:.0%}")


if __name__ == "__main__":
    main()
