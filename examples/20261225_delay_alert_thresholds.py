"""Small, dependency-free flight delay alert utility.

This script scans a list of flight event dictionaries and identifies flights
whose delay exceeds a configurable threshold. It reports basic counts and a
per-flight alert list, which can be used as a lightweight example in the
flight operations pipeline.
"""

from __future__ import annotations

from collections import Counter
from typing import Dict, Iterable, List, Tuple


Event = Dict[str, object]


def analyze_delay_alerts(events: Iterable[Event], threshold_minutes: int = 30) -> Dict[str, object]:
    """Return summary counts and alert details for delayed flights."""
    status_counts = Counter()
    alerts: List[Dict[str, object]] = []

    for event in events:
        flight_id = str(event.get("flight_id", "unknown"))
        status = str(event.get("status", "unknown"))
        delay = int(event.get("delay_minutes", 0) or 0)

        status_counts[status] += 1

        if delay >= threshold_minutes:
            alerts.append(
                {
                    "flight_id": flight_id,
                    "status": status,
                    "delay_minutes": delay,
                    "alert_level": "high" if delay >= threshold_minutes * 2 else "medium",
                }
            )

    return {
        "total_events": sum(status_counts.values()),
        "status_counts": dict(status_counts),
        "threshold_minutes": threshold_minutes,
        "alert_count": len(alerts),
        "alerts": alerts,
    }


def main() -> None:
    sample_events: List[Event] = [
        {"flight_id": "FL1001", "status": "scheduled", "delay_minutes": 0},
        {"flight_id": "FL1002", "status": "delayed", "delay_minutes": 18},
        {"flight_id": "FL1003", "status": "delayed", "delay_minutes": 35},
        {"flight_id": "FL1004", "status": "delayed", "delay_minutes": 72},
        {"flight_id": "FL1005", "status": "departed", "delay_minutes": 0},
    ]

    report = analyze_delay_alerts(sample_events, threshold_minutes=30)

    print("Flight Delay Alert Report")
    print(f"Total events: {report['total_events']}")
    print(f"Threshold: {report['threshold_minutes']} minutes")
    print(f"Alerts: {report['alert_count']}")
    print("Status counts:")
    for status, count in sorted(report["status_counts"].items()):
        print(f"  - {status}: {count}")

    if report["alerts"]:
        print("Alert details:")
        for alert in report["alerts"]:
            print(
                f"  - {alert['flight_id']} | {alert['status']} | "
                f"{alert['delay_minutes']} min | {alert['alert_level']}"
            )
    else:
        print("No flights exceeded the delay threshold.")


if __name__ == "__main__":
    main()
