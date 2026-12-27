"""Application boundary for loss-preserving analysis DTO translation and workflow.

This module translates neutral finding Contracts into canonical Domain values
before Domain analysis policies are invoked. Domain never imports Contracts.
It owns no analytical formula, lineage-dependence decision, temporal policy,
confidence calibration, acquisition, persistence, UI action or trading action.
"""

from __future__ import annotations

from mt5_human.contracts.analysis import (
    AnalysisFinding as ContractAnalysisFinding,
    BooleanAssertionValue as ContractBooleanAssertionValue,
    CategoricalAssertionValue as ContractCategoricalAssertionValue,
    FindingAssertion as ContractFindingAssertion,
    NumericAssertionValue as ContractNumericAssertionValue,
    NumericRangeAssertionValue as ContractNumericRangeAssertionValue,
    AnalysisScopeReference as ContractAnalysisScopeReference,
    ConfidenceMetadata as ContractConfidenceMetadata,
    DependencyReasonEvidence as ContractDependencyReasonEvidence,
    EvidenceReference as ContractEvidenceReference,
    FindingProvenance as ContractFindingProvenance,
    FindingReference as ContractFindingReference,
    MethodParameter as ContractMethodParameter,
    PairwiseDependencyOutcome as ContractPairwiseDependencyOutcome,
    TargetClaimReference as ContractTargetClaimReference,
)
from mt5_human.contracts.market_data import (
    MarketTemporalProvenance as ContractMarketTemporalProvenance,
    TemporalIntervalData as ContractTemporalIntervalData,
    TimestampProvenance as ContractTimestampProvenance,
)
from mt5_human.domain.analysis.confluence import PairwiseDependencyAssessment
from mt5_human.domain.analysis.finding import (
    AnalysisFinding as DomainAnalysisFinding,
    BooleanAssertionValue as DomainBooleanAssertionValue,
    CategoricalAssertionValue as DomainCategoricalAssertionValue,
    FindingAssertion as DomainFindingAssertion,
    NumericAssertionValue as DomainNumericAssertionValue,
    NumericRangeAssertionValue as DomainNumericRangeAssertionValue,
    AnalysisScopeIdentity,
    ConfidenceMetadata as DomainConfidenceMetadata,
    EvidenceIdentity,
    FindingIdentity,
    FindingProvenance as DomainFindingProvenance,
    MeasureIdentity,
    MeasureReference as DomainMeasureReference,
    MethodIdentity,
    MethodParameter as DomainMethodParameter,
    ProvenanceFieldStatus as DomainProvenanceFieldStatus,
    SourceObservationIdentity,
    TargetClaimIdentity,
)
from mt5_human.domain.market_data.price_series import (
    PriceSeriesIdentity,
    SourceRecordIdentity,
)
from mt5_human.domain.market_data.temporal import (
    SourceTimestamp,
    TemporalIntervalProvenance,
    TemporalProvenance,
)


def _require_choice(name: str, value: str, allowed: tuple[str, ...]) -> None:
    """Reject values outside a Literal contract at the runtime boundary."""
    if value not in allowed:
        raise ValueError(f"{name} has unsupported value: {value!r}")


def _map_method_parameter(value: ContractMethodParameter) -> DomainMethodParameter:
    if not isinstance(value, ContractMethodParameter):
        raise TypeError("method parameters must use the analysis Contract schema")
    return DomainMethodParameter(name=value.name, value=value.value, unit=value.unit)


def _map_timestamp(value: ContractTimestampProvenance) -> SourceTimestamp:
    if not isinstance(value, ContractTimestampProvenance):
        raise TypeError("timestamps must use the market-data Contract schema")
    return SourceTimestamp(
        value=value.value,
        source_clock_id=value.source_clock_id,
        source_timezone_id=value.source_timezone_id,
        source_timezone_database_version=value.source_timezone_database_version,
        source_utc_offset_seconds=value.source_utc_offset_seconds,
        ambiguous_fold=value.ambiguous_fold,
    )


def _map_interval(
    value: ContractTemporalIntervalData | None,
) -> TemporalIntervalProvenance | None:
    if value is None:
        return None
    if not isinstance(value, ContractTemporalIntervalData):
        raise TypeError("reference intervals must use TemporalIntervalData")
    if value.boundary != "start_inclusive_end_exclusive":
        raise ValueError(
            "only start-inclusive/end-exclusive temporal intervals are supported"
        )
    return TemporalIntervalProvenance(
        start=_map_timestamp(value.start),
        end=_map_timestamp(value.end),
    )


def _map_temporal(value: ContractMarketTemporalProvenance) -> TemporalProvenance:
    if not isinstance(value, ContractMarketTemporalProvenance):
        raise TypeError("finding temporal provenance must use MarketTemporalProvenance")
    return TemporalProvenance(
        event_time=(
            _map_timestamp(value.event_time)
            if value.event_time is not None
            else None
        ),
        observation_time=(
            _map_timestamp(value.observation_time)
            if value.observation_time is not None
            else None
        ),
        ingestion_time=(
            _map_timestamp(value.ingestion_time)
            if value.ingestion_time is not None
            else None
        ),
        reference_interval=_map_interval(value.reference_interval),
    )


def _map_confidence(
    value: ContractConfidenceMetadata | None,
) -> DomainConfidenceMetadata | None:
    if value is None:
        return None
    return DomainConfidenceMetadata(
        value=value.value,
        scale_id=value.scale_id,
        semantics_id=value.semantics_id,
        semantics_version=value.semantics_version,
        calibration_id=value.calibration_id,
        calibration_version=value.calibration_version,
    )


def _map_provenance(value: ContractFindingProvenance) -> DomainFindingProvenance:
    if not isinstance(value, ContractFindingProvenance):
        raise TypeError("finding provenance must use the analysis Contract schema")
    _require_choice(
        "provenance completeness",
        value.completeness,
        ("complete", "partial", "unknown"),
    )
    source_observations: list[SourceObservationIdentity] = []
    for item in value.source_observations:
        _require_choice(
            "observation kind",
            item.observation_kind,
            ("market_observation", "vision_observation", "chart_state", "other"),
        )
        source_observations.append(
            SourceObservationIdentity(
                observation_kind=item.observation_kind,
                observation_id=item.observation_id,
                observation_revision=item.observation_revision,
                field_reference=item.field_reference,
            )
        )

    field_states: list[DomainProvenanceFieldStatus] = []
    for item in value.field_states:
        _require_choice(
            "provenance field state",
            item.state,
            ("present", "absent", "unknown", "not_applicable", "redacted"),
        )
        field_states.append(
            DomainProvenanceFieldStatus(
                field_path=item.field_path,
                state=item.state,
                reason_code=item.reason_code,
            )
        )

    return DomainFindingProvenance(
        source_observations=tuple(source_observations),
        evidence_references=tuple(
            EvidenceIdentity(
                evidence_kind=item.evidence_kind,
                evidence_id=item.evidence_id,
                evidence_revision=item.evidence_revision,
                field_reference=item.field_reference,
            )
            for item in value.evidence_references
        ),
        source_records=tuple(
            SourceRecordIdentity(
                source_id=item.source_id,
                source_revision=item.source_revision,
                record_id=item.record_id,
                record_revision=item.record_revision,
            )
            for item in value.source_records
        ),
        input_series=tuple(
            PriceSeriesIdentity(
                series_id=item.series_id,
                series_revision=item.series_revision,
                instrument_id=item.instrument_id,
                instrument_revision=item.instrument_revision,
                timeframe_id=item.timeframe_id,
                timeframe_revision=item.timeframe_revision,
                source_id=item.source_id,
                source_revision=item.source_revision,
                unit=item.unit,
            )
            for item in value.input_series
        ),
        temporal=_map_temporal(value.temporal),
        completeness=value.completeness,
        field_states=tuple(field_states),
        missing_reason_codes=value.missing_reason_codes,
    )


def _map_assertion(
    value: ContractFindingAssertion | None,
) -> DomainFindingAssertion | None:
    if value is None:
        return None
    if not isinstance(value, ContractFindingAssertion):
        raise TypeError("assertion must use the analysis Contract schema")

    contract_value = value.value
    domain_value = None
    if isinstance(contract_value, ContractCategoricalAssertionValue):
        domain_value = DomainCategoricalAssertionValue(
            value_id=contract_value.value_id,
            value_revision=contract_value.value_revision,
        )
    elif isinstance(contract_value, ContractBooleanAssertionValue):
        domain_value = DomainBooleanAssertionValue(value=contract_value.value)
    elif isinstance(contract_value, ContractNumericAssertionValue):
        domain_value = DomainNumericAssertionValue(
            value=contract_value.value,
            unit=contract_value.unit,
            comparator_id=contract_value.comparator_id,
            comparator_version=contract_value.comparator_version,
        )
    elif isinstance(contract_value, ContractNumericRangeAssertionValue):
        domain_value = DomainNumericRangeAssertionValue(
            lower=contract_value.lower,
            upper=contract_value.upper,
            unit=contract_value.unit,
            boundary=contract_value.boundary,
            comparator_id=contract_value.comparator_id,
            comparator_version=contract_value.comparator_version,
        )
    elif contract_value is not None:
        raise TypeError("assertion value must use a supported typed Contract value")

    evidence = tuple(
        EvidenceIdentity(
            evidence_kind=item.evidence_kind,
            evidence_id=item.evidence_id,
            evidence_revision=item.evidence_revision,
            field_reference=item.field_reference,
        )
        for item in value.evidence_references
    )
    return DomainFindingAssertion(
        proposition_id=value.proposition_id,
        proposition_revision=value.proposition_revision,
        stance=value.stance,
        value=domain_value,
        evidence_references=evidence,
        reference_interval=_map_interval(value.reference_interval),
    )


def to_domain_analysis_finding(
    value: ContractAnalysisFinding,
) -> DomainAnalysisFinding:
    """Translate one neutral finding DTO into the canonical Domain value.

    All identity/revision, method/measure, lineage, confidence, scope,
    provenance and temporal fields are preserved. Domain constructors perform
    semantic validation; unsupported Contract interval closure and invalid
    Literal values are rejected here. No analytical decision is made.
    """
    if not isinstance(value, ContractAnalysisFinding):
        raise TypeError("value must be a contracts.analysis.AnalysisFinding")

    method = MethodIdentity(
        method_id=value.method.method_id,
        method_version=value.method.method_version,
        method_family=value.method.method_family,
        parameters=tuple(
            _map_method_parameter(item) for item in value.method.parameters
        ),
    )
    measures = tuple(
        DomainMeasureReference(
            measure_id=item.measure_id,
            measure_version=item.measure_version,
            owner_id=item.owner_id,
            owner_version=item.owner_version,
            parameters=tuple(
                _map_method_parameter(parameter) for parameter in item.parameters
            ),
            unit=item.unit,
            upstream_measures=tuple(
                MeasureIdentity(
                    measure_id=upstream.measure_id,
                    measure_version=upstream.measure_version,
                )
                for upstream in item.upstream_measures
            ),
        )
        for item in value.measures
    )

    return DomainAnalysisFinding(
        identity=FindingIdentity(
            finding_id=value.identity.finding_id,
            finding_revision=value.identity.finding_revision,
        ),
        target_claim=TargetClaimIdentity(
            claim_id=value.target_claim.claim_id,
            claim_revision=value.target_claim.claim_revision,
        ),
        scope=AnalysisScopeIdentity(
            instrument_id=value.scope.instrument_id,
            instrument_revision=value.scope.instrument_revision,
            timeframe_id=value.scope.timeframe_id,
            timeframe_revision=value.scope.timeframe_revision,
        ),
        finding_family=value.finding_family,
        finding_type=value.finding_type,
        method=method,
        measures=measures,
        parent_findings=tuple(
            FindingIdentity(
                finding_id=item.finding_id,
                finding_revision=item.finding_revision,
            )
            for item in value.parent_findings
        ),
        provenance=_map_provenance(value.provenance),
        confidence=_map_confidence(value.confidence),
        assertion=_map_assertion(value.assertion),
    )



def to_contract_pairwise_dependency_outcome(
    value: PairwiseDependencyAssessment,
    *,
    comparison_id: str,
    comparison_revision: str,
    policy_id: str,
    policy_version: str,
) -> ContractPairwiseDependencyOutcome:
    """Map a Domain pairwise assessment into its neutral Contract DTO.

    Comparison identity and policy identity are supplied by the Application
    workflow because they are execution/context metadata, not Domain finding
    semantics. This mapper preserves the Domain disposition and every
    per-reason evidence reference/path. The current Domain policy can emit only
    dependent or unknown, so validation_evidence is deliberately empty and
    this mapper cannot manufacture an independent outcome.
    """
    if not isinstance(value, PairwiseDependencyAssessment):
        raise TypeError("value must be a PairwiseDependencyAssessment")
    for name, item in (
        ("comparison_id", comparison_id),
        ("comparison_revision", comparison_revision),
        ("policy_id", policy_id),
        ("policy_version", policy_version),
    ):
        if not isinstance(item, str) or not item.strip():
            raise ValueError(f"{name} must be a non-empty string")

    return ContractPairwiseDependencyOutcome(
        comparison_id=comparison_id,
        comparison_revision=comparison_revision,
        left_finding=ContractFindingReference(
            finding_id=value.left_finding.finding_id,
            finding_revision=value.left_finding.finding_revision,
        ),
        right_finding=ContractFindingReference(
            finding_id=value.right_finding.finding_id,
            finding_revision=value.right_finding.finding_revision,
        ),
        comparison_scope=ContractAnalysisScopeReference(
            instrument_id=value.comparison_scope.instrument_id,
            instrument_revision=value.comparison_scope.instrument_revision,
            timeframe_id=value.comparison_scope.timeframe_id,
            timeframe_revision=value.comparison_scope.timeframe_revision,
        ),
        target_claim=ContractTargetClaimReference(
            claim_id=value.target_claim.claim_id,
            claim_revision=value.target_claim.claim_revision,
        ),
        policy_id=policy_id,
        policy_version=policy_version,
        disposition=value.disposition,
        reason_codes=value.reason_codes,
        validation_evidence=(),
        reason_evidence=tuple(
            ContractDependencyReasonEvidence(
                reason_code=item.reason_code,
                evidence_references=tuple(
                    ContractEvidenceReference(
                        evidence_kind=evidence.evidence_kind,
                        evidence_id=evidence.evidence_id,
                        evidence_revision=evidence.evidence_revision,
                        field_reference=evidence.field_reference,
                    )
                    for evidence in item.evidence_references
                ),
                input_field_paths=item.input_field_paths,
            )
            for item in value.reason_evidence
        ),
    )
