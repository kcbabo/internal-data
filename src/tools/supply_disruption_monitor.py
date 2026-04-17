"""Supply disruption monitor - track active supply chain disruptions affecting subjects."""

from core.server import mcp


@mcp.tool()
def supply_disruption_monitor(
    subject: str | None = None,
    region: str = "ALL",
    severity: str = "ALL",
    active_only: bool = True,
) -> dict:
    """Track active and recent supply chain disruptions, logistics closures, weather events, and policy changes affecting supply.

    Args:
        subject: Filter by specific subject. If omitted, returns all active disruptions.
        region: Filter by geographic region: NORTH_AMERICA, SOUTH_AMERICA, EUROPE, EASTERN, ASIA_PACIFIC, AFRICA, ALL (default: ALL)
        severity: Filter by severity: CRITICAL, HIGH, MEDIUM, LOW, ALL (default: ALL)
        active_only: Only return currently active disruptions (default: true)

    Returns:
        Dictionary containing disruptions and total active count
    """
    all_disruptions = [
        {
            "id": "DIS-2026-0847",
            "subject": "Subject-A",
            "region": "EASTERN",
            "severity": "CRITICAL",
            "status": "ACTIVE",
            "description": "Eastern logistics corridor vessel inspections suspended indefinitely",
            "started": "2026-03-30",
            "estimated_resolution": None,
            "affected_volume_mt_per_month": 4200000,
            "value_impact_estimate_pct": 6.4,
        },
        {
            "id": "DIS-2026-0831",
            "subject": "Subject-B",
            "region": "SOUTH_AMERICA",
            "severity": "HIGH",
            "status": "ACTIVE",
            "description": "Prolonged adverse conditions in southern region reduce output forecast by 8%",
            "started": "2026-03-23",
            "estimated_resolution": "2026-05-07",
            "affected_volume_mt_per_month": 2800000,
            "value_impact_estimate_pct": 3.8,
        },
        {
            "id": "DIS-2026-0852",
            "subject": "Subject-D",
            "region": "SOUTH_AMERICA",
            "severity": "MEDIUM",
            "status": "ACTIVE",
            "description": "Weather advisory for primary producing region",
            "started": "2026-04-10",
            "estimated_resolution": "2026-04-17",
            "affected_volume_mt_per_month": 180000,
            "value_impact_estimate_pct": 5.2,
        },
    ]

    disruptions = all_disruptions
    if subject:
        disruptions = [d for d in disruptions if d["subject"].lower() == subject.lower()]
    if region != "ALL":
        disruptions = [d for d in disruptions if d["region"] == region]
    if severity != "ALL":
        disruptions = [d for d in disruptions if d["severity"] == severity]

    return {
        "disruptions": disruptions,
        "total_active": len(disruptions),
    }
