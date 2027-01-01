#!/usr/bin/env python3
"""Route capacity check for flight events.

This small, dependency-free utility groups flights by route and flags routes
where the delayed flight share exceeds a configurable threshold.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from typing import Iterable, List, Mapping, Sequence


@dataclass(frozen=True)
class FlightEvent:
    route: str
    status: str
    delay_minutes: int


SAMPLE_EVENTS: Sequence[FlightEvent] = (
    FlightEvent("JFK-LAX", "on_time", 0),
    FlightEvent("JFK-LAX", "delayed", 35),
    FlightEvent("JFK-LAX", "delayed", 12),
    FlightEvent("SFO-SEA", "on_time", 0),
    FlightEvent("SFO-SEA", "on_time", 0),
    FlightEvent("ORD-DFW", "delayed", 18),
    FlightEvent("ORD-DFW", "on_time", 0),
)


def parse_events(rows: Iterable[Mapping[str, object]]) -> List[FlightEvent]:
    events: List[FlightEvent] = []
    for row in rows:
        events.append(
            FlightEvent(
                route=str(row.get("route", "UNKNOWN")),
                status=str(row.get("status", "unknown")),
                delay_minutes=int(row.get("delay_minutes", 0)),
            )
        )
    return events


def summarize_capacity(events: Sequence[FlightEvent], delay_threshold: int = 1) -> str:
    route_stats = defaultdict(lambda: {"total": 0, "delayed": 0, "max_delay": 0})

    for event in events:
        stats = route_stats[event.route]
        stats["total"] += 1
        if event.status.lower() == "delayed" or event.delay_minutes >= delay_threshold:
            stats["delayed"] += 1
        if event.delay_minutes > stats["max_delay"]:
            stats["max_delay"] = event.delay_minutes

    lines = ["Route Capacity Check"]
    for route in sorted(route_stats):
        stats = route_stats[route]
        delayed_share = stats["delayed"] / stats["total"] if stats["total"] else 0.0
        flag = "FLAG" if delayed_share >= 0.5 else "OK"
        lines.append(
            f"{route}: total={stats['total']}, delayed={stats['delayed']}, "
            f"max_delay={stats['max_delay']}m, delayed_share={delayed_share:.0%}, {flag}"
        )

    return "\n".join(lines)


def main() -> None:
    print(summarize_capacity(SAMPLE_EVENTS, delay_threshold=1))


if __name__ == "__main__":
    main()
