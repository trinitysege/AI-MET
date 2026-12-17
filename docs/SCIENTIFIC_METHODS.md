# Scientific methods and measurement considerations

This is a design-review note, not an operating procedure or final instrument specification.

## Surface energy balance
A simplified form is Rn = H + LE + G, where net radiation (Rn) is partitioned into sensible heat (H), latent heat (LE) and ground heat flux (G). Storage, advection and other terms may matter depending on site, canopy and averaging period.

## Eddy covariance
A defensible system requires decisions on instrument response, sampling and synchronisation; mounting geometry, height, fetch and footprint; calibration and diagnostics; coordinate rotation and wind conventions; time-lag and density corrections; frequency-response corrections; stationarity/turbulence tests; QC flags and uncertainty. No algorithm, threshold or instrument configuration is final in this repository. Expert review and accepted methods are required.

## Evapotranspiration and crop water
FAO Penman–Monteith is identified as a physical baseline for reference evapotranspiration. Actual crop ET and irrigation decisions require crop, growth-stage, soil, water-balance and field context. AI predictions should be compared with physical/statistical baselines and independently evaluated.

## AI and data quality
AI may support anomaly detection, sensor drift diagnostics, missing-data characterisation and prediction. Automated flags are not proof of hardware failure. Preserve raw data, record provenance and have domain experts review decisions. Validation splits must respect temporal/site dependencies to avoid leakage.

## NWP evaluation
Define variables, aggregation, spatial representativeness, forcing, model configuration and uncertainty before comparing observed and simulated fluxes. Document model version, schemes and boundary conditions. Differences can arise from measurement, representativeness, forcing or model structure; attribution requires evidence.
