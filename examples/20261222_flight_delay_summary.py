"""Small utility for the flight pipeline: summarize delayed flights from a stream of flight events.

This keeps the repo self-contained and demonstrates a simple processing step that could sit
between ingestion and dashboarding.
"""

from __future__ import annotations

from collections import Counter
from typing import Iterable, Mapping


def summarize_delays(events: Iterable[Mapping[str, object]]) -> dict[str, object]:
    """Return a tiny delay summary for flight event records.

    Each event may contain:
      - flight_id: any identifier
      - delay_minutes: numeric delay in minutes

    A flight is considered delayed when delay_minutes > 0.
    """

    total = 0
    delayed = 0
    delay_buckets: Counter[str] = Counter()

    for event in events:
        total += 1
        minutes = event.get("delay_minutes", 0)
        try:
            delay = float(minutes)
        except (TypeError, ValueError):
            delay = 0.0

        if delay > 0:
            delayed += 1
            if delay < 15:
                delay_buckets["short"] += 1
            elif delay < 60:
                delay_buckets["medium"] += 1
            else:
                delay_buckets["long"] += 1

    return {
        "total_flights": total,
        "delayed_flights": delayed,
        "on_time_flights": total - delayed,
        "delay_buckets": dict(delay_buckets),
    }


if __name__ == "__main__":
    sample_events = [
        {"flight_id": "AA100", "delay_minutes": 0},
        {"flight_id": "DL200", "delay_minutes": 12},
        {"flight_id": "UA300", "delay_minutes": 45},
        {"flight_id": "WN400", "delay_minutes": 90},
    ]
    print(summarize_delays(sample_events))
