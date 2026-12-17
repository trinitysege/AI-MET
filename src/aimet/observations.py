"""Basic observation record schema; not a scientific QC or flux-processing engine."""
from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime, timezone
from math import isfinite
from typing import Mapping


@dataclass(frozen=True, slots=True)
class Measurement:
    variable: str
    value: float
    unit: str
    instrument_id: str

    def __post_init__(self):
        if not self.variable.strip() or not self.unit.strip() or not self.instrument_id.strip():
            raise ValueError("variable, unit and instrument_id must not be empty")
        if not isfinite(float(self.value)):
            raise ValueError("measurement value must be finite")


@dataclass(frozen=True, slots=True)
class ObservationRecord:
    station_id: str
    observed_at: datetime
    measurements: tuple[Measurement, ...]
    source: str = ""

    def __post_init__(self):
        if not self.station_id.strip():
            raise ValueError("station_id must not be empty")
        if self.observed_at.tzinfo is None or self.observed_at.utcoffset() is None:
            raise ValueError("observed_at must be timezone-aware")
        if not self.measurements:
            raise ValueError("at least one measurement is required")
        keys = [(m.variable, m.instrument_id) for m in self.measurements]
        if len(keys) != len(set(keys)):
            raise ValueError("duplicate variable/instrument pair in one record")

    @property
    def observed_at_utc(self) -> datetime:
        return self.observed_at.astimezone(timezone.utc)


def record_from_mapping(payload: Mapping[str, object]) -> ObservationRecord:
    """Parse the minimal documented mapping schema."""
    try:
        station_id = str(payload["station_id"])
        observed_at = payload["observed_at"]
        raw_measurements = payload["measurements"]
    except KeyError as exc:
        raise ValueError(f"missing required field: {exc.args[0]}") from exc
    if not isinstance(observed_at, datetime):
        raise ValueError("observed_at must be a datetime object")
    if not isinstance(raw_measurements, (list, tuple)):
        raise ValueError("measurements must be a list or tuple")
    parsed = []
    for item in raw_measurements:
        if not isinstance(item, Mapping):
            raise ValueError("each measurement must be a mapping")
        try:
            parsed.append(Measurement(str(item["variable"]), float(item["value"]), str(item["unit"]), str(item["instrument_id"])))
        except KeyError as exc:
            raise ValueError(f"measurement missing required field: {exc.args[0]}") from exc
    return ObservationRecord(station_id, observed_at, tuple(parsed), str(payload.get("source", "")))
