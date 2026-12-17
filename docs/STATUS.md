# Project status

## Completed in repository
- [x] Independent AI-MET repository created.
- [x] Research proposal translated into project overview, architecture, roadmap and scientific-method notes.
- [x] Initial dependency-free observation record schema.
- [x] Automated tests for record structure, finite values, timezone handling and duplicate variable/instrument pairs.

## Not yet implemented or verified
- [ ] Scientific measurement protocol reviewed by a micrometeorology specialist.
- [ ] Instrument shortlist and site requirements approved.
- [ ] Field hardware prototype implemented and tested.
- [ ] Live telemetry, production database and dashboard implemented.
- [ ] Eddy-covariance acquisition and processing subsystem commissioned.
- [ ] AI models trained and independently validated.

The initial Python package validates record structure, timezone awareness, finite numeric values and duplicate variable/instrument pairs only. It is not a scientific sensor-QC system, does not validate physical plausibility, calculate turbulent fluxes or evapotranspiration, or ingest live instruments.
