# Research Positioning

## Proposed Paper Message

This study presents a reproducible geospatial machine-learning framework for
Sindhupalchok that moves from static susceptibility mapping to a rainfall-aware
warning visualization layer.

## What Is Novel or Valuable

The strongest contribution is the integration of four parts in one documented
workflow:

1. Multi-source raster conditioning factors.
2. Balanced landslide/non-landslide dataset construction.
3. Machine-learning susceptibility comparison and map validation.
4. Live, multi-window rainfall integration with an interactive dashboard.

The contribution is primarily applied and system-oriented. The manuscript should
be honest that the novelty is not a new machine-learning algorithm or a fully
physical early-warning model.

## Research Gap To State Carefully

Many landslide susceptibility studies produce a static map, while operational
users need information that responds to changing rainfall. This work addresses
that implementation gap by retaining a static terrain baseline and adding a
rainfall-triggered warning visualization layer.

The literature review must verify this gap with recent, directly relevant
studies from Nepal, the Himalaya, landslide susceptibility mapping, and rainfall
threshold/early-warning systems.

## Candidate Research Questions

### Primary question

How effectively can a geospatial machine-learning model identify landslide-prone
terrain in Sindhupalchok, and how can live rainfall observations update the map
for dynamic warning visualization?

### Secondary questions

1. Which conditioning factors contribute most to susceptibility predictions?
2. Does the selected model generalize under spatial block validation?
3. Are historical landslides concentrated in the High and Very High classes?
4. How does rainfall accumulation change the mapped warning distribution?

## Testable Hypotheses

- H1: Random Forest will outperform the linear baseline in predictive discrimination.
- H2: TWI, slope, rainfall, and elevation will be among the strongest predictors.
- H3: Historical landslide points will be disproportionately concentrated in High and Very High susceptibility classes.
- H4: Dynamic warning scores will increase when rainfall accumulation exceeds the selected trigger thresholds.

## Claims We Can Currently Support

- The current Random Forest test ROC-AUC is 0.924 under the recorded random split.
- The current High + Very High susceptibility classes contain 89.2% of cleaned landslide points and cover 18.1% of valid map pixels.
- The system can combine a static susceptibility raster with live Open-Meteo rainfall into a dynamic warning raster and dashboard.

## Claims We Should Not Make Yet

- That the model is proven to generalize to unseen geographic areas.
- That the warning layer predicts the exact time or location of a future landslide.
- That the rainfall thresholds are locally calibrated unless supporting evidence is added.
- That the dashboard alone demonstrates operational effectiveness.

## Experiments Needed Before Submission

1. Spatial block cross-validation.
2. Spatial holdout test area.
3. Background-sampling sensitivity analysis.
4. Feature-ablation experiments.
5. Sensitivity analysis for rainfall thresholds and dynamic-risk weights.
6. Calibration or reliability analysis for predicted probabilities.
7. Uncertainty reporting across folds and random seeds.

## Suggested Contribution Statement

The study contributes a reproducible district-scale framework that links
machine-learning susceptibility modelling with rainfall-responsive risk
visualization for a landslide-prone Himalayan district. The framework is
transferable to other districts, but its warning thresholds require local
calibration before operational deployment.

## Venue Selection Criteria

Choose a venue after the spatial-validation experiments. Prioritize:

- scope fit with remote sensing, GIS, natural hazards, or environmental modelling;
- acceptance of applied regional case studies;
- transparent peer-review and publication-ethics policies;
- reasonable article-processing charges;
- clear data/code availability requirements;
- indexing and discoverability appropriate for the team and supervisor.
