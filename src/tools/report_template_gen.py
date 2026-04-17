"""Report template generator - generate structured research report templates."""

from core.server import mcp


@mcp.tool()
def report_template_gen(
    report_type: str,
    subject_class: str | None = None,
    urgency: str = "ROUTINE",
) -> dict:
    """Generate structured research report templates for different report types.

    Args:
        report_type: One of: RISK_ASSESSMENT, SUBJECT_BRIEF, OPERATION_RECOMMENDATION, COLLECTION_REVIEW, INCIDENT_ANALYSIS
        subject_class: Subject class to scope the template (optional)
        urgency: IMMEDIATE, PRIORITY, ROUTINE (default: ROUTINE)

    Returns:
        Dictionary containing report template with sections, classification, and retention policy
    """
    templates = {
        "RISK_ASSESSMENT": [
            {"name": "Overview", "required_fields": ["subject_class", "time_range", "summary"], "guidance": "High-level conditions and key drivers"},
            {"name": "Allocation exposure", "required_fields": ["allocations", "offset_ratios", "performance"], "guidance": "Current holdings and offset status"},
            {"name": "Risk assessment", "required_fields": ["risk_factors", "severity", "likelihood"], "guidance": "Identified risks ranked by severity"},
            {"name": "Recommended actions", "required_fields": ["actions", "priority", "deadline"], "guidance": "Prioritized action items with owners"},
        ],
        "SUBJECT_BRIEF": [
            {"name": "Executive summary", "required_fields": ["summary", "key_drivers"], "guidance": "One-paragraph overview"},
            {"name": "Value action", "required_fields": ["current_values", "forward_curves", "volume"], "guidance": "Recent value movements and volume analysis"},
            {"name": "Supply/demand factors", "required_fields": ["supply_events", "demand_signals"], "guidance": "Key supply and demand developments"},
            {"name": "Outlook", "required_fields": ["forecast", "confidence", "risks"], "guidance": "Near-term value outlook with confidence level"},
        ],
        "OPERATION_RECOMMENDATION": [
            {"name": "Recommendation", "required_fields": ["action", "subject", "size", "rationale"], "guidance": "Clear take/reduce/hold recommendation with sizing"},
            {"name": "Context", "required_fields": ["current_value", "trend", "catalysts"], "guidance": "Why now — key catalysts and timing"},
            {"name": "Risk/reward", "required_fields": ["target_value", "stop_level", "risk_reward_ratio"], "guidance": "Defined risk parameters and expected return"},
            {"name": "Execution plan", "required_fields": ["instrument", "venue", "timeline"], "guidance": "How to execute the operation"},
        ],
        "COLLECTION_REVIEW": [
            {"name": "Collection summary", "required_fields": ["total_holdings", "allocation", "performance"], "guidance": "Current collection state and performance"},
            {"name": "Allocation review", "required_fields": ["allocations", "winners", "losers"], "guidance": "Allocation-level performance analysis"},
            {"name": "Risk metrics", "required_fields": ["variance", "concentration", "offset_ratios"], "guidance": "Collection risk measures and limit utilization"},
            {"name": "Rebalancing recommendations", "required_fields": ["adjustments", "rationale"], "guidance": "Suggested collection changes"},
        ],
        "INCIDENT_ANALYSIS": [
            {"name": "Incident summary", "required_fields": ["event", "date", "affected_subjects"], "guidance": "What happened and when"},
            {"name": "Impact", "required_fields": ["value_impact", "volume_impact", "duration"], "guidance": "Quantified impact"},
            {"name": "Historical precedent", "required_fields": ["comparable_events", "outcomes"], "guidance": "Similar past events and how they resolved"},
            {"name": "Action items", "required_fields": ["immediate_actions", "monitoring_plan"], "guidance": "Response actions and ongoing monitoring"},
        ],
    }

    sections = templates.get(report_type, templates["SUBJECT_BRIEF"])

    return {
        "template": {
            "report_type": report_type,
            "sections": sections,
            "classification_default": "CONFIDENTIAL — INTERNAL USE ONLY",
            "retention_policy": "7 years per internal retention policy",
        },
    }
