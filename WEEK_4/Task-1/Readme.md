# Week 4 - Task 1: Refactor Week 2 Script

## Objective

Refactor the Week 2 Yellow Taxi data ingestion and cleaning script into separate Python modules and reusable functions.

## Modules

### 1. ingestion.py

This module contains the `read_taxi_csv()` function.

It is responsible for:

- Reading the Yellow Taxi CSV file.
- Using the CSV header.
- Inferring the schema.
- Using permissive mode for reading the data.

### 2. transformation.py

This module contains the `split_valid_and_rejected()` function.

It is responsible for:

- Checking financial columns for negative values.
- Separating valid records from rejected records.
- Returning both the clean and rejected DataFrames.

### 3. validation.py

This module contains the validation functions:

- `find_negative_records()`
- `validate_clean_data()`

It checks the cleaned dataset for:

- Negative financial values.
- NULL values in financial columns.

If invalid values are found, the validation raises an error.

### 4. pipeline.py

This is the main pipeline module.

It:

1. Reads the Yellow Taxi CSV.
2. Separates clean and rejected records.
3. Counts the original, valid, and rejected records.
4. Checks that no records were lost.
5. Saves rejected records to the quarantine location.
6. Validates the clean dataset.
7. Saves the cleaned dataset as Parquet.

## Data Flow

```text
Yellow Taxi CSV
       |
       v
  ingestion.py
       |
       v
  transformation.py
       |
    +--+--+
    |     |
    v     v
 Clean  Rejected
    |     |
    v     v
validation  Quarantine
    |
    v
Clean Parquet
```

## Refactoring Result

The original Week 2 notebook contained the data ingestion, transformation, validation, and output logic together.

In Task 1, this logic has been separated into modules and reusable functions. This makes the code easier to understand, maintain, test, and reuse.

## Task Status

**Task 1: Completed**
