from datetime import datetime, timezone, timedelta
import pytest
from aimet.observations import Measurement, ObservationRecord, record_from_mapping


def test_measurement_accepts_finite_value():
    assert Measurement("air_temperature", 27.4, "degC", "sensor-01").value == 27.4


@pytest.mark.parametrize("value", [float("nan"), float("inf"), float("-inf")])
def test_measurement_rejects_non_finite_value(value):
    with pytest.raises(ValueError, match="finite"):
        Measurement("air_temperature", value, "degC", "sensor-01")


def test_record_normalises_timestamp_to_utc():
    local = datetime(2026, 1, 1, 10, tzinfo=timezone(timedelta(hours=1)))
    record = ObservationRecord("site-01", local, (Measurement("temperature", 25, "degC", "t1"),))
    assert record.observed_at_utc.hour == 9
    assert record.observed_at_utc.tzinfo == timezone.utc


def test_record_rejects_naive_timestamp():
    with pytest.raises(ValueError, match="timezone-aware"):
        ObservationRecord("site-01", datetime(2026, 1, 1), (Measurement("temperature", 25, "degC", "t1"),))


def test_record_rejects_empty_measurements():
    with pytest.raises(ValueError, match="at least one"):
        ObservationRecord("site-01", datetime.now(timezone.utc), ())


def test_record_rejects_duplicate_variable_instrument_pair():
    item = Measurement("temperature", 25, "degC", "t1")
    with pytest.raises(ValueError, match="duplicate"):
        ObservationRecord("site-01", datetime.now(timezone.utc), (item, item))


def test_mapping_parser_builds_record():
    record = record_from_mapping({"station_id":"site-01","observed_at":datetime(2026,1,1,tzinfo=timezone.utc),"measurements":[{"variable":"temperature","value":25.1,"unit":"degC","instrument_id":"t1"}]})
    assert record.measurements[0].variable == "temperature"


def test_mapping_parser_reports_missing_fields():
    with pytest.raises(ValueError, match="station_id"):
        record_from_mapping({})
