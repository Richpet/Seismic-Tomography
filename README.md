# Seismic Tomography Workflow

This repository is a structured starting point for two complementary seismology workflows:

- ambient-noise tomography
- earthquake-based tomography

The codebase is organized so that:

- raw and intermediate waveform archives stay out of Git
- processing steps are separated into small scripts
- run settings live in versioned config files
- outputs are reproducible and easy to document

## Repository layout

```text
seislib/
  archive/                 # large waveform/event archives, ignored by git
  config/                  # versioned processing and inversion settings
  docs/                    # workflow notes and experiment logs
  results/                 # generated figures, tables, models, ignored by git
  scripts/                 # small pipeline entry points
  src/                     # reusable Python package code
```

## Suggested scientific workflow

1. Build and validate station metadata.
2. Separate event-based and ambient-noise data inventories.
3. Preprocess waveforms with consistent filters, sampling, and QC.
4. Measure observables:
   - cross-correlations and dispersion for ambient noise
   - picks, delays, or travel times for earthquakes
5. Build inversion inputs and keep them versioned.
6. Run inversions into dated result folders.
7. Export maps, checkerboards, and summary reports.

Detailed guidance lives in [docs/workflow.md](/D:/Peter/seislib/docs/workflow.md).

## Environment

Use the Conda environment in [environment.yml](/D:/Peter/seislib/environment.yml).

```powershell
conda env create -f environment.yml
conda activate seis-tomo
```

## Git practice

- Commit source code, configs, and docs.
- Do not commit raw waveform archives or generated results.
- Use one commit per logical change.
- Tag stable experiment states before major inversions.

## First commands

```powershell
python scripts/00_setup.py
python scripts/01_validate_layout.py
```
