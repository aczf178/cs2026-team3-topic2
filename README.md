# Earthquake RMS Analysis

This project explores factors associated with the accuracy of earthquake location and origin-time estimates, using RMS travel-time residual (`rms`) as a measure of fit. A lower RMS means observed travel times are closer to the times predicted by the earthquake solution. RMS is a diagnostic measure, not a direct test of an arrival-time forecasting model.

## Research questions
****What factors influence earthquake arrival time accuracy? (RMS)****

The project investigates four questions:

1. **Location and station coverage:** How are epicenter location and station coverage related to arrival-time estimation error?
2. **Distance:** Is distance from the nearest named place associated with RMS?
3. **Depth:** Is earthquake depth associated with location accuracy?
4. **Time:** Does location accuracy vary over time?


## Data

The files are in [`data/`](data/):

- `data.csv` — raw earthquake records from the lecture-note dataset (16,792 rows, 22 columns).
- `cleansed_data.csv` — prepared Japan earthquake data used by the analyses (14,868 rows, 20 columns).

The cleaning script removes non-earthquake events, converts timestamps from UTC to Japan Standard Time, extracts distance and location from the place description, filters to Japan, and applies the depth- and magnitude-error filters in the script. It retains missing values where possible; individual analyses exclude rows missing the columns they need.

**Note:** `cleanse_data.py` currently has its final CSV export commented out. Running it performs the cleaning and checks but does not regenerate `data/cleansed_data.csv`.

## Repository guide

- `cleanse_data.py` — cleans and inspects `data/data.csv`.
- `magnitude_vs_rms_analysis.py` — plots magnitude, magnitude type, and magnitude station count against RMS.
- `location_vs_rms.py` — creates an earthquake heatmap and plots `nst`, `dmin`, and `gap` against RMS.
- `depth_vs_rms_analysis.py` — plots depth against RMS with LOWESS trend lines.
- `time_vs_rms_analysis.py` — plots RMS over time with a LOWESS trend line.
- `resample_data.py` — counts events in 10 km `km` windows and downsamples each window to 50 events.
- `distance_vs_rms_analysis.py` — plots distance from the nearest named place against RMS.
- `correlation.py` — compares distance/RMS correlations for the resampled and full prepared datasets.
- `notebook.ipynb` — runs the analyses in sequence and previews the prepared data.
- `AI_USAGE.md` — records how AI tools were used and what the team checked.

## Setup

Use Python 3. From the repository root, create and activate a virtual environment and install the packages used by the scripts:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install pandas numpy matplotlib seaborn cartopy jupyter
```

## Run the analyses

The prepared dataset is already provided, so the analysis scripts can be run directly from the repository root:

```powershell
python magnitude_vs_rms_analysis.py
python location_vs_rms.py
python depth_vs_rms_analysis.py
python time_vs_rms_analysis.py
```

For the distance analysis, run the resampling step first:

```powershell
python resample_data.py
python distance_vs_rms_analysis.py
python correlation.py
```

The distance workflow writes its generated CSVs and figures to `data/`. The chart scripts display plots; close each plot window to let a script continue.

To use the combined notebook, open `notebook.ipynb` in VS Code with the Jupyter extension, or run:

```powershell
jupyter lab notebook.ipynb
```

Run the notebook cells from top to bottom. Its optional cleaning cell does not save a new prepared CSV unless the export line in `cleanse_data.py` is enabled.

## Limitations

These are exploratory visual and correlation analyses, not evidence of causation. Several fields have missing values, and some groups (particularly larger earthquakes) have relatively few observations. Interpret trends with those limitations in mind. 