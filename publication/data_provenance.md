# Data Provenance

This file is the source-of-truth checklist for every dataset used in the paper.
Do not submit the manuscript until the unknown fields are completed and checked
by the team.

## Dataset Inventory

| Dataset | Role | Current project file/source | Resolution or form | Date/version | CRS | Status |
|---|---|---|---|---|---|---|
| Landslide inventory | Positive samples | `data/processed/landslide_inventory/sindhupalchowk_landslides.csv` | Point inventory | To verify | EPSG:4326 in sampled workflow | Source/date must be documented |
| District boundary | Study-area mask | `data/processed/shapefiles/sindhupalchok_boundary.shp` plus sidecar files | Vector polygon | To verify | Reprojected to EPSG:4326 where required | Confirm source and administrative version |
| Slope | Conditioning factor | `Sindhupalchok_Slope.tif` | Raster, reference grid | To verify | EPSG:4326 | Confirm DEM source and derivation |
| Elevation/DEM | Conditioning factor | `Sindhupalchok_DEM.tif` | Raster | To verify | EPSG:4326 | Confirm source, vertical units, and date |
| Aspect | Conditioning factor | `Sindhupalchok_Aspect.tif` | Raster | To verify | EPSG:4326 | Confirm derivation from DEM |
| NDVI | Conditioning factor | `Sindhupalchok_NDVI_2025_30m.tif` | 30 m raster | 2025 product | EPSG:4326 | Confirm satellite/product details |
| LULC | Conditioning factor | `Sindhupalchok_LULC_30m.tif` | 30 m categorical raster | To verify | EPSG:4326 | Document class legend and source |
| Rainfall raster | Conditioning factor | `Sindhupalchok_Rainfall_Raster.tif` | Raster | To verify | EPSG:4326 | Document source, period, and units |
| River proximity | Conditioning factor | `Sindhupalchok_RiverProximity.tif` | Raster distance | To verify | EPSG:4326 | Document river source and distance units |
| Road proximity | Conditioning factor | `Sindhupalchok_RoadProximity.tif` | Raster distance | To verify | EPSG:4326 | Document road source and distance units |
| TWI | Conditioning factor | `Sindhupalchok_TWI_2025.tif` | Raster | 2025 product | EPSG:4326 | Confirm derivation and preprocessing |
| Live rainfall | Dynamic trigger | Open-Meteo Forecast API | Point time series | Timestamped per run | API coordinates | Record API query and timestamp |

## Processing Provenance

- Raw source files were not overwritten during cleaning.
- Raster values were sampled at inventory coordinates.
- NoData/invalid values were removed before modelling.
- Continuous outliers were treated using the 1.5 x IQR rule.
- Aspect was encoded using sine and cosine because it is circular.
- LULC was one-hot encoded as a categorical variable.
- Background points were randomly sampled from valid raster pixels and filtered by nearest-landslide distance.
- The final dataset was shuffled with random seed 42.

## Dynamic Rainfall Provenance

The dynamic module requests current and hourly precipitation/rainfall from
Open-Meteo for points generated inside the district boundary. It calculates
1-hour, 3-hour, 24-hour, and 72-hour accumulations. The recorded API result must
be archived with its timestamp whenever final figures are regenerated.

## Required Evidence Before Submission

- Original source URLs or data-provider citations.
- Download or access dates.
- Dataset version/date for each raster.
- Resolution, units, NoData value, and CRS for each raster.
- LULC class definitions.
- Landslide inventory collection method and event dates, if available.
- Exact Open-Meteo query parameters and response timestamp.
- Permission/licensing checks for redistribution of derived data and figures.
