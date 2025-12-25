# Protein Purification & Analytical Characterization Platform

## Overview
This project implements a comprehensive workflow for protein purification and analytical characterization. It is designed to handle data and simulations for over 1,200 samples, utilizing various chromatography techniques and analytical methods.

## Features
- **Purification Workflow**: Simulation and data management for:
  - Affinity Chromatography
  - Ion Exchange Chromatography
  - Size Exclusion Chromatography
- **Analytical Characterization**: Tools for analyzing results from:
  - Electrophoresis (SDS-PAGE)
  - Mass Spectrometry (Protein modifications)

## Structure
- `data/`: Contains raw and processed sample data.
- `src/`: Source code for the platform.
  - `purification/`: Modules for chromatography logic.
  - `analysis/`: Modules for analytical techniques.
- `notebooks/`: Jupyter notebooks for data exploration and visualization.
- `tests/`: Unit tests.

## Usage
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the main workflow:
   ```bash
   python main.py
   ```
