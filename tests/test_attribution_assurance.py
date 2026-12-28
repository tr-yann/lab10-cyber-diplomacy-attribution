import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "03-implementation"))
from attribution_assurance import assess_attribution_record


def _evidence(item_id, group, source_type="technical_artifact", direction="SUPPORTS"):
    return {
        "id": item_id,
        "source_reference": f"evidence://{item_id}",
        "source_type": source_type,
        "collected_at": "2026-12-28T09:00:00Z",
        "integrity_verified": True,
        "chain_of_custody_reference": f"custody://{item_id}",
        "independence_group": group,
        "source_reliability": 4,
        "evidence_relevance": 4,
        "direction": direction,
        "alternative_explanation": "Shared infrastructure or third-party compromise remains possible.",
        "limitations": "Collection coverage is incomplete.",
    }


def _record(level="actor_cluster"):
    return {
        "claim_level": level,
        "hypothesis": "A cluster of related activity may be operated by one actor.",
        "evidence_cutoff": "2026-12-28T12:00:00Z",
        "evidence": [
            _evidence("E-1", "source-A", "technical_artifact"),
            _evidence("E-2", "source-B", "infrastructure", "CONTRADICTS"),
        ],
        "alternative_hypotheses": ["Shared tooling", "Compromised third-party infrastructure"],
    }


def test_actor_cluster_with_independent_sources_and_alternatives_routes_to_human_review():
    result = assess_attribution_record(_record())
    assert result["assessment_gate"] == "ELIGIBLE_FOR_HUMAN_ANALYTIC_REVIEW"
    assert result["independent_source_groups"] == 2
    assert result["supporting_items"] == 1
    assert result["contradicting_items"] == 1


def test_single_source_group_is_insufficient_for_infrastructure_link():
    record = _record("infrastructure_link")
    record["evidence"][1]["independence_group"] = "source-A"
    result = assess_attribution_record(record)
    assert result["assessment_gate"] == "INCOMPLETE_EVIDENCE"
    assert "INSUFFICIENT_INDEPENDENT_SOURCE_GROUPS" in result["evidence_gaps"]


def test_missing_alternative_hypotheses_blocks_actor_cluster_review():
    record = _record()
    record["alternative_hypotheses"] = []
    result = assess_attribution_record(record)
    assert "COMPETING_HYPOTHESES_MISSING" in result["evidence_gaps"]


def test_state_sponsorship_requires_legal_and_intelligence_review():
    record = _record("state_sponsorship")
    record["evidence"].append(_evidence("E-3", "source-C", "intelligence_reporting"))
    record["legal_review_reference"] = "legal-review://case-1"
    record["dissenting_assessment"] = "Alternative interpretation retained."
    result = assess_attribution_record(record)
    assert result["assessment_gate"] == "REQUIRES_LEGAL_AND_POLICY_REVIEW"


def test_public_attribution_requires_authorised_policy_decision():
    record = _record("public_attribution")
    record["evidence"].append(_evidence("E-3", "source-C", "intelligence_reporting"))
    record["legal_review_reference"] = "legal-review://case-1"
    record["dissenting_assessment"] = "Alternative interpretation retained."
    result = assess_attribution_record(record)
    assert "AUTHORISED_POLICY_DECISION_MISSING" in result["evidence_gaps"]
    assert result["assessment_gate"] == "INCOMPLETE_EVIDENCE"


def test_integrity_failure_and_missing_chain_of_custody_are_flagged():
    record = _record()
    record["evidence"][0]["integrity_verified"] = False
    record["evidence"][0]["chain_of_custody_reference"] = ""
    result = assess_attribution_record(record)
    assert "evidence[0]:INTEGRITY_NOT_VERIFIED" in result["evidence_gaps"]
    assert "evidence[0]:CHAIN_OF_CUSTODY_MISSING" in result["evidence_gaps"]


def test_no_automated_confidence_or_attribution_is_returned():
    result = assess_attribution_record(_record())
    assert "confidence_score" not in result
    assert "attributed_actor" not in result
    assert "No automated confidence score" in result["decision_boundary"]


def test_rejects_invalid_claim_level_and_timezone():
    with pytest.raises(ValueError, match="claim_level"):
        assess_attribution_record({"claim_level": [], "hypothesis": "x", "evidence_cutoff": "2026-12-28T10:00:00Z", "evidence": []})
    with pytest.raises(ValueError, match="timezone-aware"):
        assess_attribution_record({**_record(), "evidence_cutoff": "2026-12-28T10:00:00"})


def test_evidence_after_cutoff_is_rejected_from_review_gate():
    record = _record()
    record["evidence"][0]["collected_at"] = "2026-12-29T09:00:00Z"
    result = assess_attribution_record(record)
    assert "evidence[0]:AFTER_EVIDENCE_CUTOFF" in result["evidence_gaps"]


def test_infrastructure_claim_requires_infrastructure_source_type():
    record = _record("infrastructure_link")
    record["evidence"] = [
        _evidence("E-1", "source-A", "technical_artifact"),
        _evidence("E-2", "source-B", "technical_artifact"),
    ]
    result = assess_attribution_record(record)
    assert "INFRASTRUCTURE_EVIDENCE_MISSING" in result["evidence_gaps"]


def test_state_level_claim_requires_three_independent_source_groups():
    record = _record("state_sponsorship")
    record["evidence"] = [
        _evidence("E-1", "source-A", "technical_artifact"),
        _evidence("E-2", "source-B", "infrastructure"),
    ]
    record["legal_review_reference"] = "legal-review://case-1"
    record["dissenting_assessment"] = "Alternative interpretation retained."
    result = assess_attribution_record(record)
    assert "INSUFFICIENT_INDEPENDENT_SOURCE_GROUPS_FOR_STATE_LEVEL_CLAIM" in result["evidence_gaps"]
