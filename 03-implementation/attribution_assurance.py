"""Evidence completeness gates for cyber attribution analysis.

This tool does not calculate attribution confidence or identify an actor/state.
It checks whether a human review has the minimum structured evidence record.
"""
from __future__ import annotations

from datetime import datetime
from typing import Any

CLAIM_LEVELS = {"technical_activity", "infrastructure_link", "actor_cluster", "state_sponsorship", "public_attribution"}
SOURCE_TYPES = {"technical_artifact", "infrastructure", "intelligence_reporting", "victim_reporting", "open_source", "legal_record"}
DIRECTIONS = {"SUPPORTS", "CONTRADICTS", "NEUTRAL"}


def _timestamp(value: Any) -> bool:
    if not isinstance(value, str):
        return False
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return False
    return parsed.tzinfo is not None and parsed.utcoffset() is not None


def assess_attribution_record(record: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(record, dict):
        raise ValueError("record must be an object.")
    level = record.get("claim_level")
    if not isinstance(level, str) or level not in CLAIM_LEVELS:
        raise ValueError(f"claim_level must be one of {', '.join(sorted(CLAIM_LEVELS))}.")
    if not isinstance(record.get("hypothesis"), str) or not record["hypothesis"].strip():
        raise ValueError("hypothesis is required.")
    if not _timestamp(record.get("evidence_cutoff")):
        raise ValueError("evidence_cutoff must be timezone-aware ISO-8601.")

    evidence = record.get("evidence")
    if not isinstance(evidence, list):
        raise ValueError("evidence must be a list.")
    cutoff = datetime.fromisoformat(record["evidence_cutoff"].replace("Z", "+00:00"))
    gaps: list[str] = []
    if not evidence:
        gaps.append("NO_EVIDENCE_ITEMS")
    ids: set[str] = set()
    valid_items = []
    for index, item in enumerate(evidence):
        prefix = f"evidence[{index}]"
        if not isinstance(item, dict):
            gaps.append(f"{prefix}:NOT_AN_OBJECT")
            continue
        item_id = item.get("id")
        if not isinstance(item_id, str) or not item_id.strip() or item_id in ids:
            gaps.append(f"{prefix}:INVALID_OR_DUPLICATE_ID")
        else:
            ids.add(item_id)
        for field in ("source_reference", "independence_group", "alternative_explanation", "limitations"):
            if not isinstance(item.get(field), str) or not item[field].strip():
                gaps.append(f"{prefix}:MISSING_{field.upper()}")
        if not _timestamp(item.get("collected_at")):
            gaps.append(f"{prefix}:INVALID_TIMESTAMP")
        elif datetime.fromisoformat(item["collected_at"].replace("Z", "+00:00")) > cutoff:
            gaps.append(f"{prefix}:AFTER_EVIDENCE_CUTOFF")
        if not isinstance(item.get("integrity_verified"), bool) or not item.get("integrity_verified"):
            gaps.append(f"{prefix}:INTEGRITY_NOT_VERIFIED")
        if not isinstance(item.get("chain_of_custody_reference"), str) or not item["chain_of_custody_reference"].strip():
            gaps.append(f"{prefix}:CHAIN_OF_CUSTODY_MISSING")
        if not isinstance(item.get("source_type"), str) or item.get("source_type") not in SOURCE_TYPES:
            gaps.append(f"{prefix}:INVALID_SOURCE_TYPE")
        if not isinstance(item.get("direction"), str) or item.get("direction") not in DIRECTIONS:
            gaps.append(f"{prefix}:INVALID_DIRECTION")
        for field in ("source_reliability", "evidence_relevance"):
            value = item.get(field)
            if isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= 5:
                gaps.append(f"{prefix}:INVALID_{field.upper()}")
        if not gaps or not any(g.startswith(prefix + ":") for g in gaps):
            valid_items.append(item)

    groups = {item["independence_group"] for item in valid_items}
    source_types = {item["source_type"] for item in valid_items}
    directions = {item["direction"] for item in valid_items}
    alternatives = record.get("alternative_hypotheses")
    if not isinstance(alternatives, list) or not all(isinstance(x, str) and x.strip() for x in alternatives):
        gaps.append("ALTERNATIVE_HYPOTHESES_MUST_BE_A_LIST_OF_EXPLICIT_STATEMENTS")
        alternatives = []
    if level in {"actor_cluster", "state_sponsorship", "public_attribution"} and not alternatives:
        gaps.append("COMPETING_HYPOTHESES_MISSING")
    if level in {"infrastructure_link", "actor_cluster", "state_sponsorship", "public_attribution"} and len(groups) < 2:
        gaps.append("INSUFFICIENT_INDEPENDENT_SOURCE_GROUPS")
    if level == "technical_activity" and "technical_artifact" not in source_types:
        gaps.append("TECHNICAL_ARTIFACT_MISSING")
    if level == "infrastructure_link" and "infrastructure" not in source_types:
        gaps.append("INFRASTRUCTURE_EVIDENCE_MISSING")
    if level in {"state_sponsorship", "public_attribution"}:
        if len(groups) < 3:
            gaps.append("INSUFFICIENT_INDEPENDENT_SOURCE_GROUPS_FOR_STATE_LEVEL_CLAIM")
        if "intelligence_reporting" not in source_types:
            gaps.append("INTELLIGENCE_CORROBORATION_MISSING")
        if not isinstance(record.get("legal_review_reference"), str) or not record["legal_review_reference"].strip():
            gaps.append("LEGAL_REVIEW_REFERENCE_MISSING")
        if not isinstance(record.get("dissenting_assessment"), str) or not record["dissenting_assessment"].strip():
            gaps.append("DISSENTING_ASSESSMENT_MISSING")
    if level == "public_attribution":
        if not isinstance(record.get("authorised_policy_decision_reference"), str) or not record["authorised_policy_decision_reference"].strip():
            gaps.append("AUTHORISED_POLICY_DECISION_MISSING")

    if gaps:
        gate = "INCOMPLETE_EVIDENCE"
    elif level in {"state_sponsorship", "public_attribution"}:
        gate = "REQUIRES_LEGAL_AND_POLICY_REVIEW"
    else:
        gate = "ELIGIBLE_FOR_HUMAN_ANALYTIC_REVIEW"

    return {
        "assessment_gate": gate,
        "claim_level": level,
        "evidence_items": len(evidence),
        "valid_evidence_items": len(valid_items),
        "independent_source_groups": len(groups),
        "supporting_items": sum(item["direction"] == "SUPPORTS" for item in valid_items),
        "contradicting_items": sum(item["direction"] == "CONTRADICTS" for item in valid_items),
        "neutral_items": sum(item["direction"] == "NEUTRAL" for item in valid_items),
        "alternative_hypotheses_recorded": len(alternatives),
        "evidence_gaps": sorted(set(gaps)),
        "decision_boundary": "No automated confidence score, actor identification, state-responsibility finding or public attribution is produced.",
    }
