"""Neutral, source-labelled instrument metadata contracts.

These immutable records transport facts and their provenance only. They do not
verify sources, promote authority, acquire metadata, or define Domain policy.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from typing import Literal

InstrumentMetadataAuthority = Literal[
    "USER_CONFIGURED",
    "VISUALLY_OBSERVED",
    "EXTERNALLY_APPROVED",
]
InstrumentMetadataStatus = Literal[
    "complete", "partial", "stale", "conflicting", "unavailable"
]
InstrumentFieldState = Literal[
    "present", "unknown", "partial", "stale", "conflicting", "unavailable"
]

_AUTHORITIES = frozenset(
    {"USER_CONFIGURED", "VISUALLY_OBSERVED", "EXTERNALLY_APPROVED"}
)
_METADATA_STATUSES = frozenset(
    {"complete", "partial", "stale", "conflicting", "unavailable"}
)
_FIELD_STATES = frozenset(
    {"present", "unknown", "partial", "stale", "conflicting", "unavailable"}
)


@dataclass(frozen=True, slots=True)
class InstrumentFieldStatus:
    """Availability state for one named instrument metadata field."""

    field_name: str
    state: InstrumentFieldState
    reason_code: str | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.field_name, str) or not self.field_name.strip():
            raise ValueError("field_name must be a non-empty string")
        if self.state not in _FIELD_STATES:
            raise ValueError(f"unsupported instrument field state: {self.state!r}")
        if self.reason_code is not None and (
            not isinstance(self.reason_code, str) or not self.reason_code.strip()
        ):
            raise ValueError("reason_code must be non-empty when supplied")


@dataclass(frozen=True, slots=True)
class InstrumentSpecificationData:
    """Neutral instrument facts tied to one source and one provenance state.

    Decimal values are transported without conversion or inferred precision.
    A consumer must separately validate source authority and Domain invariants.
    """

    instrument_id: str
    instrument_revision: str
    source_id: str
    source_revision: str
    authority: InstrumentMetadataAuthority
    status: InstrumentMetadataStatus
    price_unit: str | None = None
    digits: int | None = None
    point_size: Decimal | None = None
    tick_size: Decimal | None = None
    tick_value: Decimal | None = None
    tick_value_unit: str | None = None
    contract_size: Decimal | None = None
    contract_size_unit: str | None = None
    observed_at: datetime | None = None
    configured_at: datetime | None = None
    approval_reference: str | None = None
    field_states: tuple[InstrumentFieldStatus, ...] = ()

    def __post_init__(self) -> None:
        for name in (
            "instrument_id", "instrument_revision", "source_id", "source_revision"
        ):
            value = getattr(self, name)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{name} must be a non-empty string")
        if self.authority not in _AUTHORITIES:
            raise ValueError(f"unsupported instrument metadata authority: {self.authority!r}")
        if self.status not in _METADATA_STATUSES:
            raise ValueError(f"unsupported instrument metadata status: {self.status!r}")
        if not isinstance(self.field_states, tuple):
            raise TypeError("field_states must be a tuple")
        if any(not isinstance(item, InstrumentFieldStatus) for item in self.field_states):
            raise TypeError("field_states must contain InstrumentFieldStatus values")
        names = [item.field_name for item in self.field_states]
        if len(names) != len(set(names)):
            raise ValueError("field_states must not contain duplicate field names")
        for name, value in (("observed_at", self.observed_at),
                            ("configured_at", self.configured_at)):
            if value is not None and (
                value.tzinfo is None or value.utcoffset() is None
            ):
                raise ValueError(f"{name} must be timezone-aware")
        if self.authority == "VISUALLY_OBSERVED" and self.observed_at is None:
            raise ValueError("VISUALLY_OBSERVED metadata requires observed_at")
        if self.authority == "USER_CONFIGURED" and self.configured_at is None:
            raise ValueError("USER_CONFIGURED metadata requires configured_at")
        if self.authority == "EXTERNALLY_APPROVED" and not (
            isinstance(self.approval_reference, str) and self.approval_reference.strip()
        ):
            raise ValueError("EXTERNALLY_APPROVED metadata requires approval_reference")
