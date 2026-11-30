# Week 4 - Task 2: Configuration Management

## Objective

Move application settings and file paths out of the main pipeline and place them in a separate configuration file.

## Configuration File

The project uses `config.py` to store the following settings:

- `INPUT_PATH`
- `QUARANTINE_PATH`
- `OUTPUT_PATH`

## config.py

The configuration file contains the paths used by the Yellow Taxi pipeline:

```python
INPUT_PATH = (
    "/Volumes/workspace/default/"
    "yellow_taxi_volume/"
    "yellow_tripdata_2016-01.csv"
)

QUARANTINE_PATH = (
    "/Volumes/workspace/default/"
    "yellow_taxi_volume/"
    "quarantine/negative_records"
)

OUTPUT_PATH = (
    "/Volumes/workspace/default/"
    "yellow_taxi_volume/"
    "yellow_taxi_clean"
)
