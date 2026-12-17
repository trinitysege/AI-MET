# AI-MET
## AI-Enabled Micrometeorological Observation, Land–Atmosphere Exchange and Precision Agriculture Intelligence Platform

AI-MET is an independent research and engineering initiative based in Nigeria. It aims to develop a modular environmental observation and intelligence platform combining micrometeorological instrumentation, embedded systems, IoT, scientific data engineering, physical modelling and artificial intelligence.

**Project status:** concept and early engineering development. This repository does not represent an approved university project, commissioned field station, funded programme, or operational measurement network. Scientific scope, instruments, deployment sites, budget and schedule remain subject to feasibility assessment and expert review.

## Research direction

AI-MET is organised around four connected measurement domains:

1. **Atmospheric observations** — air temperature, relative humidity, wind speed and direction, pressure, precipitation and radiation.
2. **Soil and land-surface observations** — soil moisture and temperature, electrical conductivity, soil pH where justified, and ground heat flux.
3. **Radiation and vegetation observations** — net radiation, photosynthetically active radiation, canopy temperature, leaf wetness and other vegetation indicators.
4. **Micrometeorological turbulent fluxes** — high-frequency, synchronised wind and scalar measurements for estimating sensible heat, latent heat, momentum and gas exchanges using scientifically appropriate methods such as eddy covariance.

The scientific foundation is the exchange of energy, water, momentum and gases between the land surface and atmosphere. A simplified surface energy balance is:

`Rn = H + LE + G`

where `Rn` is net radiation, `H` sensible heat flux, `LE` latent heat flux and `G` ground heat flux. Storage, advection and other terms may be required depending on the site and experimental design.

## Two principal research applications

### 1. Numerical weather prediction and atmospheric research
Investigate how observed land–atmosphere exchanges can support evaluation of surface-energy exchange processes, land-surface parameterisations and selected modelling systems, including the Weather Research and Forecasting (WRF) model.

Indicative research question: How accurately do selected numerical weather prediction and land-surface schemes represent surface-energy and moisture exchanges under tropical environmental conditions?

### 2. Precision agriculture and environmental intelligence
Combine atmospheric, soil and vegetation observations to investigate reference and actual evapotranspiration, soil-water balance, crop-water stress and irrigation decision support. Recommendations must be validated against field observations and agricultural requirements before any automated irrigation control is considered.

Indicative research question: Can locally measured micrometeorological fluxes, soil moisture and atmospheric variables improve evapotranspiration estimation and irrigation decision-making for agricultural systems in southwestern Nigeria?

## Proposed technical architecture

| Layer | Candidate components |
|---|---|
| Environmental sensing | Weather, soil, radiation, vegetation and flux instruments |
| Embedded acquisition | STM32-based nodes, industrial interfaces and dedicated high-frequency DAQ |
| Communications | RS-485, Modbus, SDI-12, LoRaWAN, Ethernet and cellular links |
| Edge and data infrastructure | Linux gateway, MQTT, structured databases and cloud storage |
| Intelligence and presentation | Python scientific computing, AI/ML, APIs, dashboards and visualisation |

Candidate technologies include embedded C, FreeRTOS where appropriate, Linux, Python, MQTT, PostgreSQL/TimescaleDB, React, Grafana, PyTorch, scikit-learn and WRF. These are options for technical evaluation, not a claim that they have all been selected or implemented.

A dedicated scientific data-acquisition path is envisaged for high-frequency flux instruments; such data should not be forced through a conventional low-rate microcontroller telemetry pipeline.

## Development roadmap

1. **Scientific definition and technical design:** refine research questions, measurement methods, instrument requirements, site criteria and data-acquisition specifications.
2. **Initial environmental monitoring prototype:** develop atmospheric and soil nodes, radiation integration, embedded acquisition, local storage, communications and a basic dashboard.
3. **Environmental data and analytics platform:** establish data pipelines and research database; develop sensor diagnostics, evapotranspiration calculations, soil-water analysis and initial predictive models.
4. **Advanced micrometeorological measurements:** evaluate and integrate sonic anemometry, fast-response gas analysis, high-frequency acquisition, flux processing, calibration and quality-control procedures.
5. **Scientific modelling and validation:** compare observations with WRF or other selected model output; validate agricultural water-demand estimates and AI models against independent observations.

The proposed initial programme is 12 months, but the sequence and timing will be revised based on scientific advice, technical feasibility, instrument availability and resources.

## Expected outputs

- System engineering documentation, architecture, wiring and installation specifications.
- An automated environmental monitoring prototype.
- A micrometeorological flux measurement and processing subsystem, if technically and financially feasible.
- An environmental data platform for collection, processing, visualisation and retrieval.
- AI-assisted sensor diagnostics, environmental prediction, evapotranspiration and crop-water-stress analytics.
- Numerical weather prediction evaluation and precision-agriculture decision-support research.
- Research datasets, technical reports, capacity building and potential scientific publications, subject to validation and appropriate collaboration.

## Repository structure

```
docs/                  Research scope, architecture, roadmap and methodology
src/aimet/              Early software foundation (being developed)
tests/                  Automated tests
```

## Scientific integrity and collaboration

AI-MET is presented as an independent initiative led by its project initiator and technical lead. No university, research group, professor, funding body or institution is represented as having approved, funded, supervised or agreed to collaborate on the project. Scientific mentorship and collaboration are invitations only and require separate agreement.

Instrument selection, eddy-covariance design, flux calculations, measurement heights, calibration, siting and data-processing protocols require review against established micrometeorological standards and expert guidance before field deployment.

## Getting involved

The immediate priority is scientific refinement and a realistic, staged prototype scope—not premature equipment procurement. Contributions and reviews should distinguish proposed capabilities from verified implementation.

See [docs/PROJECT_OVERVIEW.md](docs/PROJECT_OVERVIEW.md), [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) and [docs/ROADMAP.md](docs/ROADMAP.md).
