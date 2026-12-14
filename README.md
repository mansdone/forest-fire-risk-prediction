# Forest Fire Risk: Data Pipeline

The data pipeline behind a team capstone project at PES University that predicts
daily forest-fire risk across the Western Ghats forest belt of **Karnataka, Kerala
and Tamil Nadu**. It turns raw NASA satellite fire detections and NASA climate
data into a clean, aligned, model-ready dataset.

This repository holds the data preparation stage. The models (XGBoost, a CNN on
terrain and vegetation, and a cellular-automata spread simulator) live in the
team's main project repository.

## What it produces

| File (`data/processed/`) | Rows | What it is |
|---|---|---|
| `Final_Fire_Labels.csv` | 104,374 | Vegetation-fire detections snapped to the climate grid, one row per cell per day |
| `Final_Master_Weather_2021_2026.csv` | 99,954 | Daily humidity, precipitation, soil moisture and wind for 54 grid cells, 2021–2026 |
| `Intelligent_Weather_Risk.csv` | 99,954 | Per-cell daily risk factors and a combined weather-risk score |

Coverage: 10.5–14.5° N, 75.0–78.1° E, on the NASA POWER grid (0.5° × 0.625°,
about 55 × 68 km per cell).

## Data sources

- **NASA FIRMS**: VIIRS active-fire archives from two satellites (Suomi NPP and
  NOAA-20).
- **NASA POWER**: daily relative humidity (`RH2M`), corrected precipitation
  (`PRECTOTCORR`), topsoil wetness (`GWETTOP`), and wind speed and direction at 2 m
  (`WS2M`, `WD2M`).

## Pipeline

```
NASA FIRMS (VIIRS SV + J1)           NASA POWER (5 variables)
          │                                     │
01_extract_hotspots                 03a–03e  clean each variable
  merge both satellites               strip headers, drop -999,
  keep vegetation fires only          min-max normalise
  keep high + nominal confidence                │
  de-duplicate                        04_merge_weather
          │                             inner join on LAT, LON, YEAR, DOY
02_build_fire_labels                            │
  snap to the 0.5° × 0.625° grid      05_weather_risk
  add YEAR / day-of-year                humidity: sigmoid
          │                             wind: quadratic
          ▼                             soil: hinge below 0.5
  Final_Fire_Labels.csv                 rain: suppression multiplier
                                                ▼
                                      Intelligent_Weather_Risk.csv
```

## Running it

```bash
pip install pandas numpy scikit-learn
```

Put the raw downloads in `data/raw/` (or point `FIRE_RAW_DIR` at them):

```
data/raw/
├── hotspots/            fire_archive_SV-C2_*.csv, fire_archive_J1V-C2_*.csv
├── relative_humidity/   NASA POWER CSVs
├── precipitation/
├── soil_moisture/
├── wind_speed/
└── wind_dir/
```

Then run the scripts in order from `scripts/`:

```bash
cd scripts
python 01_extract_hotspots.py
python 02_build_fire_labels.py
python 03a_clean_humidity.py        # and 03b to 03e
python 04_merge_weather.py
python 05_weather_risk.py
```

The processed outputs are committed, so you can start from `data/processed/`
without downloading anything.

## Known limitations

- **Two risk terms are on the wrong scale.** Steps 03b and 03d min-max normalise
  precipitation and wind speed to 0–1, but step 05 applies thresholds written for
  raw units (rain > 2.5 mm, wind² / 15² m/s). As a result the rain suppression
  never fires and wind risk stays below 0.005, so the combined score is driven by
  humidity and soil moisture. The fix is to compute the risk terms from
  un-normalised values.
- The grid is coarse (about 55 × 68 km), which limits how local a prediction can be.

## Team

PES University capstone, 2026, built by a team of four. My part was the risk
heatmaps, top-5 hotspot ranking and blind-test validation.
