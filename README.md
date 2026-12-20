# Train Punctuality in Switzerland: Temporal, Spatial and Meteorological Factors

**Group Name:** Group Z
**Authors:** Morabia Simon, Corniere Derek, Adriano Mandrà, Yassir Silini
University of Lausanne

## About the project

We study how the delays of the Swiss trains are linked to the weather. We use the measured times of about 55 million train stops in 2025 (all Swiss stations and train operators) and the daily and hourly measurements of the MeteoSwiss stations. To separate the weather from the usual patterns of the network (time of day, month, line), we mostly compare each station with itself in the same month.

The report is in `report/report.qmd` (rendered as `report/report.html`), and all the code is in the notebook `src/Project_DSMfM_Group_Z.ipynb`.

## Data

| Data | Source | In the repository |
|---|---|---|
| Train data (Ist-Daten), 12 monthly files of 2025 | [opentransportdata.swiss, actual data archive](https://archive.opentransportdata.swiss/actual_data_archive.html) | Only the summaries made by the notebook, in `data/processed/istdaten_agg_clean/` and `istdaten_stops/` (the raw ZIP files, around 600 MB per month, are not kept) |
| Stations (DiDok, service points) | [SBB Open Data](https://data.sbb.ch/explore/dataset/dienststellen-gemass-opentransportdataswiss/) | `data/raw/DiDok.csv` |
| Daily weather (SwissMetNet and precipitation network) | [MeteoSwiss open data](https://data.geo.admin.ch/browser/index.html#/collections/ch.meteoschweiz.ogd-smn) | Joined with the train data in `data/processed/delays_weather_station_day.parquet` and `delays_weather_snow_station_day.parquet` |
| Hourly weather 2025 | MeteoSwiss open data (same collections) | `data/raw/meteoswiss_hourly_2025.parquet` |
| Borders of the cantons (only for the maps) | [click_that_hood, Code for Germany](https://github.com/codeforgermany/click_that_hood) | `data/raw/switzerland_cantons.geojson` |

The files of the repository are enough to render the report. To build them again from the raw data, run the notebook (see below). It downloads the monthly ZIP files of the train data one by one (only if the summary of the month does not exist yet), and it reads the daily weather files directly from the MeteoSwiss website. This needs an internet connection and takes a long time.

## How to reproduce the results

1. Install [Quarto](https://quarto.org/docs/get-started/) and create the Python environment:

   ```bash
   conda create -n dsmfm_project python
   conda activate dsmfm_project
   python -m pip install -r requirements.txt
   ```

2. Run the notebook `src/Project_DSMfM_Group_Z.ipynb` from top to bottom (from the `src/` folder, because it uses the relative paths `../data/...`). Parts 1 to 5 download and prepare the data, and part 6 contains the code of the report.

3. Render the report from the project root:

   ```bash
   quarto render report/report.qmd
   ```

4. Optional: check that the code of the report is the same as in the notebook:

   ```bash
   python src/check_report_notebook.py
   ```

## Project structure

```
.
├── data/
│   ├── raw/           # DiDok stations, hourly weather, borders of the cantons
│   └── processed/     # summaries of the train data and station-day tables
├── report/
│   ├── sections/      # sections of the report (.qmd files)
│   ├── report.qmd     # main report file
│   ├── report.html    # rendered report
│   └── references.bib # bibliography
├── src/
│   ├── Project_DSMfM_Group_Z.ipynb  # all the code of the project
│   ├── check_report_notebook.py     # compares the code of the report and of the notebook
│   └── project_setup.py             # paths and settings used by the report
└── requirements.txt
```

The project structure comes from the [data science template](https://github.com/Unco3892/datascience-template) of Ilia Azizi.
