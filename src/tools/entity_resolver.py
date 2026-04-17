"""Entity resolver tool - cross-reference producers, distributors, venues, and external partners."""

from core.server import mcp


@mcp.tool()
def entity_resolver(
    query_names: list[str],
    entity_types: list[str] | None = None,
    fuzzy_match: bool = True,
) -> dict:
    """Cross-reference producers, distributors, venues, and external partners across public filings, transaction records, and corporate registries.

    Args:
        query_names: Entity names to resolve
        entity_types: Filter by type: PRODUCER, DISTRIBUTOR, VENUE, BROKER, GOVERNMENT_BODY, ALL (optional, default: ALL)
        fuzzy_match: Enable fuzzy/alias matching (default: true)

    Returns:
        Dictionary containing matched results and unresolved names
    """
    known_entities = {
        "cargill": {
            "entity_id": "ENT-00284",
            "canonical_name": "Cargill, Incorporated",
            "entity_type": "PRODUCER",
            "jurisdiction": "US",
            "known_aliases": ["Cargill Inc", "Cargill AG"],
            "subjects": ["Subject-A", "Subject-C", "Subject-B", "Subject-E"],
            "last_filing_date": "2026-03-01",
        },
        "adm": {
            "entity_id": "ENT-00291",
            "canonical_name": "Archer-Daniels-Midland Company",
            "entity_type": "PRODUCER",
            "jurisdiction": "US",
            "known_aliases": ["ADM", "Archer Daniels"],
            "subjects": ["Subject-C", "Subject-B", "Subject-A", "Subject-F"],
            "last_filing_date": "2026-02-15",
        },
        "bunge": {
            "entity_id": "ENT-00305",
            "canonical_name": "Bunge Global SA",
            "entity_type": "DISTRIBUTOR",
            "jurisdiction": "CH",
            "known_aliases": ["Bunge Limited", "Bunge Ltd"],
            "subjects": ["Subject-B", "Subject-A", "Subject-C", "Subject-G"],
            "last_filing_date": "2026-03-10",
        },
    }

    results = []
    unresolved = []

    for name in query_names:
        key = name.lower().strip()
        if key in known_entities:
            results.append({
                "query_name": name,
                "matches": [known_entities[key]],
            })
        else:
            # Generate a plausible match for unknown entities
            results.append({
                "query_name": name,
                "matches": [
                    {
                        "entity_id": f"ENT-{abs(hash(name)) % 100000:05d}",
                        "canonical_name": name.title(),
                        "entity_type": "PRODUCER",
                        "jurisdiction": "US",
                        "known_aliases": [],
                        "subjects": [],
                        "last_filing_date": "2026-01-01",
                    }
                ],
            })

    return {
        "results": results,
        "unresolved": unresolved,
    }
