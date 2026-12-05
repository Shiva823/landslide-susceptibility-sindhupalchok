# Publication Draft

## Working Title

**Geospatial Machine-Learning-Based Landslide Susceptibility Mapping and Rainfall-Responsive Warning Visualization for Sindhupalchok District, Nepal**

This title reflects the two connected components of the project:

1. A static, spatial landslide susceptibility model based on geospatial conditioning factors.
2. A rainfall-responsive warning visualization layer built on top of the static susceptibility map.

The wording uses "warning visualization" rather than "operational early-warning system" because the rainfall thresholds and dynamic-risk weights still require local calibration and independent temporal validation.

## Research Problem

Landslide susceptibility mapping has developed from GIS-based statistical methods,
such as logistic regression, to machine-learning approaches that model the
relationship between historical landslide inventories and terrain, hydrological,
environmental, land-cover, and anthropogenic conditioning factors. These methods
are useful for identifying where landslides are more likely to occur. However,
susceptibility mapping is primarily a spatial problem: it describes the relative
propensity of locations to experience landsliding, but it does not by itself
describe how the warning level should change when rainfall conditions change.

This limitation is important in Sindhupalchok District, Nepal, where steep and
dissected terrain interacts with monsoon rainfall, wetness accumulation, roads,
rivers, vegetation, and land-cover conditions. A static susceptibility map can
identify terrain that is inherently more prone to failure, while a rainfall-only
threshold can indicate that triggering conditions are increasing. When these
components are considered separately, the spatial vulnerability of the terrain
and the temporal influence of rainfall are not represented together in a single
decision-support workflow.

The reviewed literature demonstrates the value of machine-learning susceptibility
mapping and model comparison. Surveys identify susceptibility mapping, landslide
detection, and temporal forecasting as related but distinct research categories.
Comparative studies have applied Random Forest, Support Vector Machine, Logistic
Regression, and other classifiers to produce probability-based susceptibility
maps. Nepalese case studies, including work in Baglung District, show the
relevance of machine-learning susceptibility mapping to mountainous Nepal. Other
rainfall-responsive studies combine susceptibility information with rainfall
duration or accumulated rainfall, but such approaches commonly require detailed
historical event-rainfall records, locally calibrated thresholds, monitoring
networks, or physically based models.

The specific research problem addressed by this study is therefore the lack of a
localized and reproducible framework for Sindhupalchok that connects:

1. A machine-learning susceptibility map based on multiple geospatial conditioning factors;
2. Historical landslide-based validation of the mapped susceptibility classes; and
3. A rainfall-responsive warning visualization layer that can be updated when current rainfall conditions change.

This project addresses the problem by constructing a cleaned and balanced
landslide/non-landslide dataset from nine geospatial conditioning factors,
comparing Random Forest, Support Vector Machine, and Logistic Regression models,
validating the resulting susceptibility map against historical landslide points,
and combining the static susceptibility probability with multi-window rainfall
trigger scores from the Open-Meteo API. The results are delivered through an
interactive dashboard intended to make the outputs accessible to users without
specialist GIS software.

The project does not claim to predict the exact time or location of a future
landslide, and the dynamic component is not presented as a fully calibrated
operational early-warning system. Instead, it is a reproducible decision-support
prototype that demonstrates how static terrain susceptibility can be combined
with changing rainfall conditions. Stronger claims require spatial validation,
historical rainfall-event validation, local threshold calibration, and uncertainty
analysis.

## Research Question

### Primary Research Question

How effectively can a reproducible geospatial machine-learning framework identify
landslide-susceptible areas in Sindhupalchok District, and how can the resulting
static susceptibility information be combined with changing rainfall conditions
to produce a rainfall-responsive warning visualization?

### Sub-questions

1. Which combination of terrain, environmental, land-cover, hydrological, and
   anthropogenic conditioning factors contributes most to the prediction of
   landslide susceptibility in Sindhupalchok?

2. Which of the evaluated models—Random Forest, Support Vector Machine, or
   Logistic Regression—provides the strongest predictive performance for the
   prepared landslide/non-landslide dataset?

3. Are historical landslide locations disproportionately concentrated in the
   High and Very High susceptibility classes produced by the selected model?

4. How does the integration of multi-window rainfall accumulation modify the
   spatial distribution of warning levels when compared with the static
   susceptibility map?

5. To what extent can the proposed workflow support practical interpretation and
   exploration through an interactive dashboard, while remaining transparent
   about uncertainty, rainfall-threshold assumptions, and limitations?

### Scope of the Question

The research question concerns spatial susceptibility and rainfall-responsive
warning visualization. It does not claim to predict the exact time, magnitude,
or physical failure mechanism of an individual future landslide. Any claim about
operational early-warning performance would require locally calibrated rainfall
thresholds, historical event-rainfall validation, and independent spatial or
temporal testing.

## Objectives

The overall objective of this study is to develop and evaluate a reproducible
geospatial machine-learning workflow for landslide susceptibility mapping and
rainfall-responsive warning visualization in Sindhupalchok District, Nepal.

The specific objectives are to:

1. Compile and document a district-scale landslide inventory, boundary dataset,
   and nine raster conditioning factors representing terrain, vegetation,
   land-cover, rainfall, hydrology, and anthropogenic influence.

2. Examine the distributions, spatial patterns, missing values, correlations,
   and potential outliers of the landslide inventory and raster predictors.

3. Clean the inventory samples using explicit NoData, domain-range, and
   continuous-feature outlier rules while preserving the raw source files.

4. Construct a balanced modelling dataset by combining cleaned landslide points
   with valid background points sampled from the raster stack.

5. Compare Random Forest, Support Vector Machine, and Logistic Regression using
   a reproducible stratified train/test design and common evaluation metrics.

6. Identify the relative contribution of the conditioning factors and transform
   the strongest model's predicted probabilities into five susceptibility classes.

7. Validate the spatial concentration of historical landslide points within the
   susceptibility classes and, before publication, evaluate geographic
   generalization using spatial block or spatial holdout validation.

8. Integrate rainfall accumulation over 1-hour, 3-hour, 24-hour, and 72-hour
   windows with the static susceptibility baseline to generate a dynamic warning
   visualization.

9. Implement an interactive dashboard that exposes the static susceptibility,
   dynamic warning, rainfall samples, and historical landslide inventory in a
   form that can be explored by non-specialist users.

## Contributions

### Methodological contribution

The study provides a reproducible workflow that connects data cleaning,
balanced geospatial feature construction, comparative machine-learning
classification, probability-based susceptibility mapping, and historical map
validation. The workflow explicitly handles circular aspect, categorical LULC,
NoData values, background sampling, and auditable cleaning decisions.

### Regional contribution

The study produces a district-scale susceptibility assessment for Sindhupalchok
using a locally relevant landslide inventory and a multi-source raster feature
stack. It adds evidence for the roles of TWI, slope, rainfall, elevation,
vegetation, and proximity factors in the selected modelling framework.

### Dynamic-risk contribution

The study demonstrates how a static susceptibility baseline can be combined with
multi-window rainfall accumulation to produce a rainfall-responsive warning
layer. The dynamic layer is intentionally presented as a decision-support
prototype, with its thresholds and weights made explicit rather than presented
as a fully calibrated physical early-warning model.

### Practical contribution

The Pahiro Alert dashboard translates raster maps, rainfall signals, warning
classes, and inventory points into an interactive interface. This provides a
practical route for inspecting the results without requiring users to operate a
desktop GIS application.

### Reproducibility contribution

The project organizes the processing stages as an executable pipeline with
recorded outputs, model metrics, cleaning reports, validation tables, raster
outputs, and web-app assets. The publication version must additionally document
the exact input-data versions and spatial-validation experiments.

## Related Work

### Classical GIS and statistical susceptibility mapping

Earlier susceptibility studies formulated landslide mapping as a relationship
between landslide presence/absence and explanatory variables such as slope,
aspect, elevation, lithology, lineaments, and roads. Ayalew and Yamagishi used
GIS-based logistic regression to estimate landslide probability and classify the
study area into susceptibility categories. This work provides the statistical
foundation for treating susceptibility as a probability-based spatial
classification problem and motivates Logistic Regression as an interpretable
baseline in the present study.

### Machine-learning susceptibility mapping

Machine-learning studies extend the susceptibility problem by modelling nonlinear
relationships and interactions among conditioning factors. Ado et al. reviewed
the use of machine learning in landslide susceptibility mapping and summarized
the importance of factor selection, inventory quality, sampling design, and
evaluation methods. Tehrani et al. further distinguish landslide detection,
spatial susceptibility forecasting, and temporal forecasting as related but
different categories. These reviews support the use of multiple complementary
models rather than presenting one algorithm as universally optimal.

Ageenko et al. compared Random Forest, Support Vector Machine, and Logistic
Regression for probability-based susceptibility mapping and included external
geographic validation. Their modelling structure is closely related to the
comparative design adopted in this project. It also highlights the importance of
testing whether performance transfers beyond the random samples used for model
training.

### Nepalese case studies

Chalise et al. applied Random Forest and CART to landslide susceptibility mapping
in Baglung District, Nepal, using landslide and non-landslide points together
with multiple conditioning factors. The study demonstrates the relevance of
machine-learning susceptibility mapping in Nepal's mountainous terrain and the
use of ROC/AUC and error-matrix evaluation. The present study extends this
regional direction to Sindhupalchok, uses a different conditioning-factor stack,
compares three common classifiers, and adds a rainfall-responsive visualization
layer.

### Dynamic rainfall-responsive warning

The broader landslide-ML literature distinguishes static susceptibility from
temporal forecasting and rainfall-triggered warning. Dynamic approaches combine
spatial susceptibility with rainfall duration, intensity, accumulated rainfall,
or other time-varying signals. Their main challenge is that rainfall thresholds
are highly dependent on local climate, geology, soil, inventory completeness,
and the availability of event-linked rainfall observations.

The present study adopts a deliberately transparent intermediate approach. It
keeps the machine-learning susceptibility map as a static terrain baseline and
adds a multi-window rainfall trigger from Open-Meteo. This makes the system easy
to update and visualize, but it does not replace locally calibrated rainfall
threshold research. The publication must therefore evaluate the dynamic layer as
a warning-visualization framework and clearly report the assumptions behind its
thresholds and weighting.

### Research gap addressed by this study

The reviewed studies establish strong foundations for statistical susceptibility
mapping, comparative machine-learning modelling, and rainfall-triggered warning.
However, there is a practical gap between these strands for Sindhupalchok: a
localized, reproducible workflow that combines multi-factor susceptibility,
historical validation, changing rainfall information, and an accessible
interactive interface. This study addresses that integration gap while identifying
spatial validation and rainfall-threshold calibration as necessary next steps for
stronger scientific and operational claims.

## Study Area

Sindhupalchok District is located in Bagmati Province in central-eastern Nepal
within the Himalayan mountain region. The district is characterized by strongly
dissected and mountainous terrain, substantial elevation variation, steep slopes,
river valleys, and settlements and transport corridors that interact with slope
stability. Seasonal monsoon rainfall is an important triggering condition, while
roads, drainage networks, vegetation, land cover, and local wetness accumulation
influence the spatial distribution of susceptible terrain.

The project boundary and raster stack cover approximately 85.44--86.07 degrees
east longitude and 27.61--28.20 degrees north latitude. The final susceptibility
and dynamic-risk rasters use EPSG:4326 and share the reference grid of the slope
raster, with 2,167 rows and 2,313 columns. The exact study-area mask is defined
by the Sindhupalchok boundary shapefile stored in the project.

Sindhupalchok was selected because it is an appropriate case study for a
district-scale susceptibility and warning framework: the terrain provides strong
topographic contrasts, landslide inventory points are available for supervised
modelling, and rainfall is an important temporal trigger. The study is intended
to support relative susceptibility assessment and decision-support visualization;
it is not a substitute for site-specific geotechnical investigation or local
emergency-management protocols.

## Data Sources and Provenance

The study uses a historical landslide inventory, a district boundary, nine
conditioning-factor rasters, and current rainfall observations. The project
files contain the processed data and outputs, but the final manuscript must
record the original provider, acquisition date, product name, spatial
resolution, units, CRS, NoData value, and processing steps for every input.

| Dataset | Use | Current project representation | Provenance status |
|---|---|---|---|
| Landslide inventory | Positive samples and validation | `sindhupalchowk_landslides.csv` | Source, event dates, and completeness must be documented |
| District boundary | Study-area mask and rainfall-point generation | `sindhupalchok_boundary.shp` | Provider and administrative version must be documented |
| DEM/elevation | Terrain conditioning factor | `Sindhupalchok_DEM.tif` | Original DEM source, date, and vertical units must be verified |
| Slope | Terrain conditioning factor | `Sindhupalchok_Slope.tif` | DEM derivation and slope units must be verified |
| Aspect | Terrain conditioning factor | `Sindhupalchok_Aspect.tif` | DEM derivation and angle convention must be verified |
| NDVI | Vegetation conditioning factor | `Sindhupalchok_NDVI_2025_30m.tif` | Satellite/product and acquisition period must be documented |
| LULC | Categorical land-cover conditioning factor | `Sindhupalchok_LULC_30m.tif` | Product source, date, and class legend must be documented |
| Rainfall raster | Static rainfall conditioning factor | `Sindhupalchok_Rainfall_Raster.tif` | Source, period, units, and aggregation must be documented |
| River proximity | Hydrological/proximity conditioning factor | `Sindhupalchok_RiverProximity.tif` | River source, distance units, and processing must be documented |
| Road proximity | Anthropogenic/proximity conditioning factor | `Sindhupalchok_RoadProximity.tif` | Road source, date, distance units, and processing must be documented |
| TWI | Hydrological terrain conditioning factor | `Sindhupalchok_TWI_2025.tif` | Derivation, DEM source, and units must be documented |
| Live rainfall | Dynamic trigger layer | Open-Meteo API point observations | Query parameters and timestamp must be archived for each final run |

All final rasters are handled in EPSG:4326 in the current workflow. The final
paper must verify whether the input rasters were originally produced in another
CRS and explain any reprojection or resampling. The raw inventory and source
rasters were preserved while creating cleaned modelling outputs.

## Conditioning Factors

The model uses nine factors selected to represent terrain morphology,
hydrological behaviour, vegetation and land cover, rainfall, and human or river
proximity:

- **Slope:** represents terrain steepness and gravitational instability.
- **Elevation:** represents broad topographic and environmental variation.
- **Aspect:** represents slope orientation; it is encoded circularly rather than
  treated as a linear numeric variable.
- **NDVI:** represents vegetation condition and surface cover.
- **LULC:** represents categorical land-cover classes.
- **Rainfall:** represents the static rainfall conditioning layer used by the
  susceptibility model.
- **River Proximity:** represents hydrological and valley-related influence.
- **Road Proximity:** represents possible anthropogenic slope disturbance and
  road-cut influence.
- **TWI:** represents potential water accumulation and terrain wetness.

The manuscript must distinguish the static rainfall raster used as a model
predictor from the live rainfall observations used by the dynamic warning layer.

## Methodology

### Data Cleaning

The raw inventory contained 1,434 points. Raster predictors were sampled at the
inventory coordinates. Five points were removed because at least one required
raster value was missing or NoData. Physical and domain checks were applied to
coordinates and feature values, and duplicate longitude/latitude pairs were
checked. No duplicate coordinate pairs were observed in the raw inventory.

For continuous, non-circular variables, potential outliers were identified using
the 1.5 x IQR rule after missing-value cleaning. Aspect was excluded from normal
linear outlier removal because 0 and 360 degrees represent adjacent directions.
LULC was treated as categorical, so its class codes were not removed as numeric
outliers. The resulting clean landslide dataset contained 1,109 points.

This cleaning is an analytical choice rather than proof that every removed point
is erroneous. The publication experiments should include a sensitivity analysis
with alternative outlier treatments.

### Feature Engineering

Aspect angle $a$ was converted into two circular features:

`Aspect_sin = sin(a)` and `Aspect_cos = cos(a)`.

This prevents the artificial discontinuity between directions near 0 and 360
degrees. LULC was treated as a categorical variable and one-hot encoded within
the modelling pipeline. Numeric features were standardized for SVM and Logistic
Regression, while the Random Forest used unscaled numeric inputs. The same
feature transformations were used during raster-wide prediction.

### Balanced Dataset Construction

The 1,109 cleaned inventory points were assigned `landslide = 1`. An equal
number of background points were sampled from valid raster cells and assigned
`landslide = 0`. Candidate background points were filtered using a KD-tree so
that they were more than 0.0009 degrees from known landslide points. Duplicate
background coordinates were removed, and the final dataset was shuffled using
random seed 42.

The final balanced dataset contained 2,218 rows. The background class should be
described as sampled non-landslide/background locations, not as confirmed
landslide-free observations. Background-sampling sensitivity is required before
publication.

### Machine-Learning Models

Three classifiers were evaluated:

- **Random Forest:** 300 trees, minimum leaf size 2, balanced class weights,
  random seed 42, and parallel training.
- **Support Vector Machine:** RBF kernel, $C=2.0$, balanced class weights, and
  calibrated probability output.
- **Logistic Regression:** maximum 2,000 iterations and balanced class weights.

Each model was implemented in a scikit-learn pipeline. The preprocessing stage
handled numeric variables and one-hot encoded LULC. Model selection was based on
test ROC-AUC, while accuracy, precision, recall, and F1-score were also reported.
The publication analysis should add PR-AUC, probability calibration, and spatial
fold uncertainty.

### Train/Test and Spatial Validation

The current baseline used a stratified 80/20 split with random seed 42. The
training set contained 1,774 rows and the test set contained 444 rows. Both
sets were class-balanced: 887/887 in training and 222/222 in testing.

The current result is an internal random-split evaluation. Because nearby
geospatial samples can be similar, a random split may provide an optimistic
estimate of geographic generalization. Before submission, the study must add
spatial block cross-validation and preferably a contiguous spatial holdout. The
final manuscript should report both random-split and spatial-validation results,
clearly labelling which one supports each claim.

### Dynamic Rainfall Warning Formulation

Rainfall was sampled at points generated inside the district boundary and
retrieved from the Open-Meteo hourly/current API. Four accumulation windows were
used: 1 hour, 3 hours, 24 hours, and 72 hours. The current code uses thresholds
of 20, 40, 100, and 180 mm for those windows, respectively. Each window is
normalized against its threshold and combined into a rainfall trigger score.

The rainfall trigger is interpolated across the susceptibility raster. The
current dynamic score is:

`Dynamic risk = 0.65S + 0.35R + 0.25(S x R)`

where $S$ is static susceptibility and $R$ is the interpolated rainfall trigger.
The result is clipped to the interval [0, 1] and classified into Low, Guarded,
Moderate, High, and Severe warning classes.

The thresholds and weights are explicit implementation assumptions. They should
not be described as locally calibrated unless historical rainfall-event data and
validation support that claim. A threshold/weight sensitivity analysis is a
required publication experiment.

## Results

### Exploratory Data Analysis

EDA identified usable raster coverage within the district, approximately 37--38%
NoData outside the masked study region for most high-resolution rasters, and
feature distributions with different scales and skewness. The landslide-point
boxplots indicated potential outliers in rainfall, road proximity, elevation,
TWI, slope, and river proximity. Correlation and spatial plots were used to
inspect redundancy and spatial structure before modelling.

### Dataset and Preprocessing Results

The raw inventory contained 1,434 points. After raster sampling and cleaning,
1,109 landslide points remained. The final balanced modelling dataset contained
1,109 landslide points and 1,109 background points. The stratified split produced
1,774 training rows and 444 test rows.

The raw source files were preserved. Cleaning outputs include the cleaned
inventory, removed-row audit, outlier bounds, and preprocessing report.

### Model Comparison

The current random-split results were:

| Model | ROC-AUC | Accuracy | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|
| Random Forest | 0.924 | 0.860 | 0.828 | 0.910 | 0.867 |
| SVM | 0.921 | 0.851 | 0.822 | 0.896 | 0.858 |
| Logistic Regression | 0.871 | 0.795 | 0.789 | 0.806 | 0.797 |

Random Forest was selected as the baseline model. PR-AUC, calibration, spatial
fold metrics, and uncertainty intervals are not yet available and must be added
before the final publication claims are written.

### Feature Importance

The recorded Random Forest importance ranking was led by TWI (20.7%), slope
(16.5%), rainfall (13.3%), elevation (12.4%), NDVI (8.5%), road proximity
(8.5%), river proximity (6.5%), and the combined aspect components (10.6%).
LULC one-hot encoded classes contributed smaller individual shares.

These values describe model feature usage, not causal effects. Feature importance
should be interpreted alongside correlation, ablation, permutation importance,
and spatial-validation stability before making causal statements.

### Static Susceptibility Map

The selected Random Forest generated a continuous probability raster on the
reference grid. The raster was classified into Very Low, Low, Moderate, High,
and Very High classes using probability intervals of 0.0--0.2, 0.2--0.4,
0.4--0.6, 0.6--0.8, and 0.8--1.0. The classified map and the inventory overlay
are presented in the susceptibility validation figure.

### Susceptibility Validation

In the recorded validation output, the mean susceptibility probability at clean
landslide points was 0.815. The High and Very High classes contained 89.2% of
cleaned landslide points and covered 18.1% of valid map pixels.

This is a useful concentration result, but it is not independent external
validation because the map and inventory are connected through the modelling
workflow. The final paper must add spatial holdout validation and explain the
distinction between map concentration and out-of-sample predictive performance.

### Dynamic Warning Results

The recorded dynamic run used Open-Meteo rainfall observations timestamped in the
saved output files. It reported maximum rainfall values of 2.5 mm over 1 hour,
6.5 mm over 3 hours, 39.5 mm over 24 hours, and 68.8 mm over 72 hours. The
maximum rainfall trigger score was 0.395. High and Severe warning classes covered
8.3% of the valid map area, while Severe covered approximately 0.0% after
rounding in the report.

These values are time-dependent and should be regenerated immediately before
the final manuscript and labelled with the API timestamp. The dynamic results
must also include threshold/weight sensitivity and, if possible, historical
event-based validation.

## Discussion

The baseline results indicate that nonlinear ensemble modelling can separate
landslide and background samples using the available multi-source predictors.
The strong importance of TWI and slope is consistent with the role of wetness
accumulation and terrain steepness in slope instability. Rainfall and elevation
also contribute substantially, supporting the use of both terrain and climatic
information.

The susceptibility validation shows that historical landslide points are
concentrated in the upper susceptibility classes. This supports the usefulness
of the map for relative prioritization, but the result should not be interpreted
as proof of causal relationships or independent future prediction until spatial
validation is completed.

The dynamic warning layer adds temporal context by increasing or decreasing the
warning score according to recent multi-window rainfall. Its value is practical
and visual: it links a static terrain baseline to changing rainfall conditions.
Its limitation is equally important: the thresholds and weights are not yet
locally calibrated. The system should therefore be discussed as a transparent
prototype for decision support and further research.

## Limitations

1. The landslide inventory may be incomplete or spatially biased toward mapped,
   accessible, or reported events.
2. Background points are sampled locations rather than confirmed landslide-free
   observations.
3. The current random split may allow spatial similarity between training and
   test samples; spatial block or spatial holdout validation is required.
4. The raster resolution and alignment may not capture local geological,
   geotechnical, or drainage controls at individual slope scale.
5. The dynamic rainfall thresholds and score weights are heuristic until locally
   calibrated with event-linked rainfall data.
6. The Open-Meteo API introduces dependency on data availability, spatial
   interpolation, and forecast/observation uncertainty.
7. Feature importance indicates predictive contribution, not causation.
8. The current system estimates relative susceptibility and warning scores; it
   does not forecast exact landslide timing, magnitude, displacement, or failure
   mechanism.
9. The project does not yet quantify probability calibration or uncertainty
   intervals across spatial folds and random seeds.

## Conclusion

The project establishes a reproducible framework for district-scale landslide
susceptibility mapping and rainfall-responsive warning visualization in
Sindhupalchok District. A Random Forest baseline performed best among the three
evaluated classifiers under the current random split, and the susceptibility map
concentrated most cleaned historical landslide points in the High and Very High
classes. The dynamic layer further connected this static spatial baseline with
recent rainfall accumulation over multiple time windows and exposed the results
through the Pahiro Alert dashboard.

For publication, this conclusion must be updated after spatial validation,
background-sampling sensitivity, probability calibration, and rainfall-threshold
sensitivity experiments. The final wording should claim a validated relative
susceptibility and decision-support framework, not a fully operational early-
warning system, unless additional evidence supports that stronger claim.

## Data Availability

The processed modelling tables, reports, figures, and code outputs are organized
inside the project repository. The original landslide inventory, boundary,
rasters, and third-party source datasets must be reviewed for redistribution
rights before publication. If the original data cannot be openly shared, the
paper should provide source links, access instructions, file names, preprocessing
descriptions, and derived summaries sufficient for independent reproduction.

The final version should include a data-availability statement approved by the
supervisor and consistent with the selected journal's policy.

## Code Availability

The project code is organized under `src/` and is orchestrated through
`main.py`. The main stages are EDA, preprocessing, feature construction, model
training, susceptibility validation, dynamic rainfall risk, and web-app export.
The dashboard can be served using `python -m src.serve_web_app` after the
required assets are generated.

Before submission, create a public repository release or archival DOI, record
the exact commit used for manuscript results, export the environment/package
versions, and provide a reproducibility command sequence. The current local
repository path is not sufficient as a publication code-availability statement.

## Author Contributions

The five student authors and supervisor should agree on the final author order
and contribution roles before submission. The contribution statement should
cover conceptualization, data curation, geospatial processing, methodology,
software, validation, visualization, manuscript drafting, supervision, and
project administration. Do not assign authorship or order automatically from
the team list; confirm it with all contributors and the supervisor.

## Funding and Conflicts of Interest

Funding and conflict-of-interest statements are pending confirmation from the
team and supervisor. If there was no external funding, the final manuscript may
state that no specific external funding was received, subject to institutional
confirmation. Any use of paid data, platform support, or institutional resources
must be disclosed according to the target venue.

## Acknowledgements

The final manuscript should acknowledge the Department of Computer Science and
Engineering, Kathmandu University, the project supervisor, and the providers of
the datasets and platforms used in the study. The current project documentation
identifies Open-Meteo, Google Earth Engine, OpenStreetMap contributors, and any
supplementary climate or rainfall sources as requiring acknowledgement or
citation. Exact wording and licensing acknowledgements should be checked before
submission.

## References

The final reference list must be rebuilt in the citation style required by the
selected journal. Every non-trivial claim in the Introduction, Related Work,
Methods, and Discussion must have a verified primary or authoritative citation.
The initial literature set below is a starting point, not the final bibliography.

### Initial Literature Set

- Ado et al. (2022), *Landslide Susceptibility Mapping Using Machine Learning: A Literature Survey*. [Remote Sensing](https://www.mdpi.com/2072-4292/14/13/3029).
- Ageenko et al. (2022), *Landslide Susceptibility Mapping Using Machine Learning: A Danish Case Study*. [ISPRS International Journal of Geo-Information](https://www.mdpi.com/2220-9964/11/6/324).
- Tehrani et al. (2022), *Machine learning and landslide studies: recent advances and applications*. [Natural Hazards](https://link.springer.com/article/10.1007/s11069-022-05423-7).
- Chalise et al. (2022), *Landslide Susceptibility Mapping using Machine Learning Approach: A Case Study of Baglung District, Nepal*. [Journal on Geoinformatics Nepal](https://www.researchgate.net/publication/362619443_Landslide_Susceptibility_Mapping_using_Machine_Learning_Approach_A_Case_Study_of_Baglung_District_Nepal).
- Ayalew and Yamagishi (2005), *The application of GIS-based logistic regression for landslide susceptibility mapping in the Kakuda-Yahiko Mountains, Central Japan*. [Geomorphology](https://www.researchgate.net/profile/Hiromitsu-Yamagishi/publication/222830581_The_application_of_GIS-based_logistic_regression_for_landslide_susceptibility_mapping_in_the_Kakuda-Yahiko_Mountains_Central_Japan/links/5f9e7cf6458515b7cfaf085d/The-application-of-GIS-based-logistic-regression-for-landslide-susceptibility-mapping-in-the-Kakuda-Yahiko-Mountains-Central-Japan.pdf).
