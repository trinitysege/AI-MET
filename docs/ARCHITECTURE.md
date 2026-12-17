# Proposed system architecture

This records candidate architecture only; it does not imply procurement, deployment or working integration.

| Layer | Purpose | Candidate components |
|---|---|---|
| Environmental sensing | Weather, soil, radiation, vegetation and flux observations | Instrument-specific sensors |
| Embedded acquisition | Read, timestamp and buffer observations | STM32, embedded C, FreeRTOS where suitable |
| Communications | Transfer station telemetry | RS-485, Modbus, SDI-12, LoRaWAN, Ethernet, cellular/4G |
| Edge/data infrastructure | Buffer, ingest, validate, store and serve | Linux gateway, MQTT, PostgreSQL/TimescaleDB, cloud storage |
| Intelligence/presentation | Analysis, modelling, APIs and dashboards | Python, scientific libraries, PyTorch/scikit-learn, React, Grafana, WRF workflows |

## Subsystems
- **Atmospheric:** temperature, humidity, wind, pressure, precipitation and incoming radiation.
- **Soil/land surface:** moisture, temperature at selected depths, conductivity, pH where justified and ground heat flux.
- **Radiation/vegetation:** net radiometry, PAR, canopy temperature and leaf wetness.
- **High-frequency flux:** proposed 3-D sonic anemometer, fast-response infrared gas analyser for CO2/water vapour, dedicated high-frequency DAQ, synchronisation and calibration support.

High-frequency flux acquisition requires a dedicated scientific DAQ and processing path; it should not be treated as ordinary low-rate microcontroller telemetry. Sampling, mounting, footprint, synchronisation, coordinate rotation, density/spectral corrections, stationarity, QC and uncertainty procedures require specialist design and review.

## Data flow
1. Instruments produce values with units and instrument metadata.
2. Embedded nodes or dedicated DAQ timestamp and buffer data.
3. Telemetry moves to a Linux edge gateway; local buffering supports network outages.
4. Ingestion validates schema, identity, timestamps, units and integrity while preserving raw data.
5. QC pipelines add flags and provenance without silently overwriting source observations.
6. Structured time-series storage supports queries, derived products and visualisation.
7. Versioned, documented datasets feed research exports and modelling workflows.

## Data principles
Preserve raw and derived records separately; record units explicitly; use UTC internally while retaining source clock metadata; track station, instrument, calibration and firmware identifiers; record QC flags and processing versions; and remember that a range check is not proof of scientific validity.

Security, device identity, authenticated transport, secrets management, least privilege, backups, monitoring and recovery are future design requirements, not implemented features.
