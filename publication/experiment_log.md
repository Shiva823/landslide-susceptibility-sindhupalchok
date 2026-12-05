# Experiment Log

Use this log for every experiment after the current project baseline. Record the
date, code version, input data version, configuration, output paths, and result.

## Baseline Experiments Already Completed

| Experiment | Configuration | Main result | Evidence |
|---|---|---|---|
| EDA | Nine raster factors plus inventory sampling | NoData and outlier patterns identified | `outputs/figures/fig1_dataset_overview.png` through `fig6_spatial_maps.png` |
| Cleaning | Missing/domain rules plus 1.5 x IQR continuous-feature filtering | 1,109 clean landslide samples from 1,434 raw points | `reports/data_cleaning_summary.md` |
| Feature construction | 1,109 landslides plus 1,109 background points, seed 42 | Balanced dataset with 2,218 rows | `data/processed/landslide_inventory/feature_build_report.csv` |
| Random split modelling | Stratified 80/20 split | Random Forest test ROC-AUC 0.924 | `outputs/models/model_metrics.csv` |
| Static validation | Five probability classes | 89.2% of cleaned landslides in High + Very High | `outputs/maps/susceptibility_class_summary.csv` |
| Dynamic warning | Open-Meteo, 1h/3h/24h/72h windows | 8.3% High + Severe area in recorded run | `outputs/maps/dynamic_risk_summary.csv` |

## Publication Experiments To Run

### Experiment P1: Spatial block validation

- Objective: test geographic generalization.
- Design: divide the district into spatial blocks; hold out complete blocks.
- Report: fold ROC-AUC, PR-AUC, F1, recall, precision, balanced accuracy.
- Required outputs: fold metrics CSV, validation-map figure, summary table.
- Status: Not yet completed.

### Experiment P2: Spatial holdout test

- Objective: evaluate performance in geographically unseen areas.
- Design: hold out a contiguous region or grouped spatial clusters.
- Status: Not yet completed.

### Experiment P3: Feature ablation

- Compare all features, terrain-only, hydrology-only, rainfall-only, and no-proximity configurations.
- Report performance change and feature-importance stability.
- Status: Not yet completed.

### Experiment P4: Background-sampling sensitivity

- Repeat background sampling with several seeds and sample sizes.
- Report variation in model metrics and susceptibility-area percentages.
- Status: Not yet completed.

### Experiment P5: Probability calibration

- Evaluate reliability of predicted probabilities using calibration curves and Brier score.
- Status: Not yet completed.

### Experiment P6: Dynamic-risk sensitivity

- Test alternative rainfall thresholds and susceptibility/rainfall weights.
- Report how High/Severe area changes under each scenario.
- Status: Not yet completed.

## Entry Template

```text
Experiment ID:
Date:
Author:
Git commit or code version:
Input data version:
Question:
Design:
Parameters:
Command:
Outputs:
Main result:
Interpretation:
Limitations:
Decision:
```
