# Earthquake Tomography And Ambient-Noise Workflow

## 1. Project philosophy

Keep the repository split between:

- code and configuration that belong in Git
- waveform archives and generated results that do not

This lets you rerun the science while keeping the repository lightweight.

## 2. Recommended folder responsibilities

- `archive/`
  Store downloaded waveform files, event folders, station XML, and other bulky inputs.
- `config/`
  Store all tunable parameters as YAML files.
- `scripts/`
  Keep thin entry-point scripts named in execution order.
- `src/seistomo/`
  Put reusable processing, QC, measurement, inversion, and plotting logic here.
- `results/`
  Write outputs into dated subfolders such as `results/ambient_noise/2026-03-26_run01/`.
- `docs/`
  Keep experiment notes, assumptions, and result summaries here.

## 3. Ambient-noise tomography pipeline

### Stage A: Network and metadata

1. Define study area and station list.
2. Save station metadata in `archive/metadata/`.
3. Validate coordinates, elevation, channel codes, and availability.

### Stage B: Waveform acquisition

1. Download continuous waveform data.
2. Partition by network, station, and day.
3. Record data gaps and failed downloads.

### Stage C: Preprocessing

1. Remove mean, trend, and instrument response where appropriate.
2. Resample to a common rate.
3. Apply temporal normalization if needed.
4. Apply spectral whitening if part of the design.
5. Segment data into fixed windows.
6. Reject windows that fail QC.

### Stage D: Correlation and stacking

1. Compute station-pair cross-correlations.
2. Stack daily or weekly correlations.
3. Track signal-to-noise ratio for each pair.
4. Save pair metadata and QC statistics.

### Stage E: Dispersion measurements

1. Extract empirical Green's functions.
2. Measure group and/or phase velocity dispersion.
3. Reject unstable periods or low-SNR pairs.
4. Store measurements in tabular form.

### Stage F: Tomographic inversion

1. Build period-by-period inversion datasets.
2. Choose grid spacing based on path density.
3. Run regularized inversions.
4. Test damping and smoothing sensitivity.
5. Run checkerboard or spike tests.

### Stage G: Interpretation

1. Plot period-dependent velocity maps.
2. Compare with geology, tectonics, and crustal structure.
3. Summarize robust anomalies only where resolution is adequate.

## 4. Earthquake tomography pipeline

### Stage A: Catalog and station preparation

1. Build an event catalog for the study window.
2. Merge station metadata.
3. Filter events by magnitude, depth, azimuthal coverage, and station count.

### Stage B: Event waveform preprocessing

1. Organize event folders by origin time or event id.
2. Standardize channel naming and sampling rate.
3. Remove bad traces and clipped records.
4. Apply phase-specific filters.

### Stage C: Picking and travel-time measurement

1. Pick P and S arrivals manually, semi-automatically, or automatically.
2. Assign pick quality classes.
3. Store residuals and uncertainties.
4. Export inversion-ready travel-time tables.

### Stage D: Initial model and geometry

1. Choose a reference velocity model.
2. Define inversion grid and depth parameterization.
3. Check event-station ray coverage before inversion.

### Stage E: Inversion and relocation

1. Relocate events if the method requires iterative relocation.
2. Invert for velocity perturbations and station corrections.
3. Monitor RMS reduction and parameter stability.
4. Run resolution tests and synthetic recovery tests.

### Stage F: Validation

1. Compare residuals before and after inversion.
2. Inspect poorly resolved cells.
3. Avoid geological interpretation outside well-sampled regions.

## 5. Coding workflow

Use this pattern for every stage:

1. Put parameters in `config/*.yaml`.
2. Keep script files small and task-specific.
3. Move reusable logic into `src/seistomo/`.
4. Write outputs into a timestamped subfolder in `results/`.
5. Log important assumptions in `docs/run_log.md`.

## 6. Minimal script order

1. `scripts/00_setup.py`
2. `scripts/01_validate_layout.py`
3. `scripts/10_prepare_metadata.py`
4. `scripts/20_ambient_noise_pipeline.py`
5. `scripts/30_earthquake_tomography_pipeline.py`

## 7. Version-control rules

- Commit configs before each scientific run.
- Use commit messages that tie code changes to processing changes.
- Keep result folders out of Git unless they contain tiny curated example outputs.
- Add a short note to `docs/run_log.md` after each major inversion.

## 8. What to build next

The next coding step should be:

1. validate the current folder layout
2. add metadata readers and QC helpers
3. implement ambient-noise preprocessing and station-pair bookkeeping
4. implement earthquake catalog and travel-time table generation
