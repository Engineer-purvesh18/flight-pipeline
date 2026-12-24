"""Generate a tiny route-level delay report from flight event records.

This dependency-free example groups records by route and counts delayed flights,
then prints a simple percentage summary.
"""

from collections import defaultdict


SAMPLE_EVENTS = [
    {"flight_id": "FL100", "route": "JFK-LAX", "status": "delayed"},
    {"flight_id": "FL101", "route": "JFK-LAX", "status": "on_time"},
    {"flight_id": "FL102", "route": "JFK-LAX", "status": "delayed"},
    {"flight_id": "FL200", "route": "SFO-SEA", "status": "on_time"},
    {"flight_id": "FL201", "route": "SFO-SEA", "status": "delayed"},
    {"flight_id": "FL300", "route": "ORD-MIA", "status": "cancelled"},
]


def build_route_delay_report(events):
    totals = defaultdict(int)
    delayed = defaultdict(int)

    for event in events:
        route = event.get("route", "unknown")
        status = event.get("status", "unknown")
        totals[route] += 1
        if status == "delayed":
            delayed[route] += 1

    report = []
    for route in sorted(totals):
        count = totals[route]
        delay_count = delayed[route]
        delay_pct = (delay_count / count * 100.0) if count else 0.0
        report.append(
            {
                "route": route,
                "total_flights": count,
                "delayed_flights": delay_count,
                "delay_rate_pct": round(delay_pct, 1),
            }
        )
    return report


if __name__ == "__main__":
    print("Route delay report")
    for row in build_route_delay_report(SAMPLE_EVENTS):
        print(
            f"{row['route']}: total={row['total_flights']}, "
            f"delayed={row['delayed_flights']}, delay_rate={row['delay_rate_pct']}%"
        )
