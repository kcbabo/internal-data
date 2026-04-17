"""Signal query tool - search and retrieve data signals."""

from core.server import mcp


@mcp.tool()
def signal_query(
    subject_class: str,
    subject: str | None = None,
    time_range_days: int = 30,
    signal_type: str = "ALL",
) -> dict:
    """Search and retrieve data signals including current pricing, forward curves, volume, and activity events.

    Args:
        subject_class: Subject category to query. One of: primary, metals, energy, softs, all
        subject: Specific subject name (e.g. "Subject-A", "Subject-C", "Subject-B"). If omitted, returns all subjects in the class.
        time_range_days: Lookback window in days (default: 30)
        signal_type: Filter by signal type: VALUE_MOVE, VOLUME_SPIKE, FORWARD_CURVE_SHIFT, CORPORATE_ACTION, ALL (default: ALL)

    Returns:
        Dictionary containing signals, total count, and query timestamp
    """
    all_signals = [
        {
            "date": "2026-03-30",
            "subject": "Subject-A",
            "signal_type": "VALUE_MOVE",
            "description": "Eastern export corridor suspended — vessel inspections halted",
            "impact": "POSITIVE",
            "magnitude": "HIGH",
            "current_value_usd": 7.82,
            "value_change_pct": 6.4,
            "forward_front_month_usd": 8.15,
            "volume_vs_avg": 2.1,
        },
        {
            "date": "2026-04-03",
            "subject": "Subject-B",
            "signal_type": "VALUE_MOVE",
            "description": "Southern region revised Q2 output forecast down 8% due to adverse conditions",
            "impact": "POSITIVE",
            "magnitude": "MEDIUM",
            "current_value_usd": 14.20,
            "value_change_pct": 3.8,
            "forward_front_month_usd": 14.65,
            "volume_vs_avg": 1.6,
        },
        {
            "date": "2026-04-07",
            "subject": "Subject-C",
            "signal_type": "VALUE_MOVE",
            "description": "External quarterly report showed inventories 12% above consensus estimate",
            "impact": "NEGATIVE",
            "magnitude": "HIGH",
            "current_value_usd": 4.45,
            "value_change_pct": -4.1,
            "forward_front_month_usd": 4.38,
            "volume_vs_avg": 2.4,
        },
        {
            "date": "2026-04-10",
            "subject": "Subject-D",
            "signal_type": "VALUE_MOVE",
            "description": "Weather advisory issued for primary producing region through next week",
            "impact": "POSITIVE",
            "magnitude": "MEDIUM",
            "current_value_usd": 2.48,
            "value_change_pct": 5.2,
            "forward_front_month_usd": 2.61,
            "volume_vs_avg": 1.8,
        },
    ]

    if subject:
        signals = [s for s in all_signals if s["subject"].lower() == subject.lower()]
    else:
        signals = all_signals

    return {
        "signals": signals,
        "total_signals": len(signals),
        "query_timestamp": "2026-04-13T14:30:00Z",
    }
