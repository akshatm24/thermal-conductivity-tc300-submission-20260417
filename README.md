# Thermal Conductivity Prediction at 300 K

This repository contains the final notebook, presentation materials, dataset, and exported analysis artifacts for the `TC_300` study.

## Repository Contents

- `notebooks/structured_ppt.ipynb`  
  Final Colab-friendly notebook covering data preparation, Track-A regression, Track-B regression, classification, and PCA.
- `data/raw/thermal_data.xlsx`  
  Input dataset used by the notebook.
- `outputs/docs/`  
  Exported result tables generated from the notebook.
- `outputs/figures/`  
  Figures generated during the notebook run.
- `ppt/Final_Thermal_Presentation_Structured.tex`  
  LaTeX source for the final presentation.
- `ppt/Final_Thermal_Presentation_Structured.pdf`  
  Compiled presentation PDF.
- `ppt/figures/` and `ppt/assets/`  
  Figures and assets required to compile the presentation.
- `scripts/make_trackb_pdp_grid.py`  
  Utility script for arranging the Track-B partial dependence plots in a 2x2 layout.

## Running the Notebook

1. Open `notebooks/structured_ppt.ipynb` in Google Colab or Jupyter.
2. Keep the repository structure unchanged so the notebook can locate `data/raw/thermal_data.xlsx`.
3. Run the notebook from top to bottom.
4. The notebook exports result tables to `outputs/docs/` and figures to `outputs/figures/`.

## Building the Presentation

1. Confirm that the required PNG files are available under `ppt/figures/`.
2. If required, regenerate the Track-B PDP grid with:

```bash
python scripts/make_trackb_pdp_grid.py
```

3. Compile the presentation from the repository root with:

```bash
tectonic ppt/Final_Thermal_Presentation_Structured.tex
```
