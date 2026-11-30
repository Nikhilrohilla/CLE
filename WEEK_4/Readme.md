# Week 4 - Code Refactoring, Configuration, Testing and Linting

## Overview

Week 4 focuses on improving the Yellow Taxi data pipeline developed in Week 2.

The Week 2 Yellow Taxi ingestion and cleaning workflow was refactored into reusable Python modules and functions. Configuration settings were separated from application logic, unit tests were added using pytest, and Ruff linting and Python type hints were introduced to improve code quality.

---

# Task 1 - Refactor Week 2 Script

## Objective

Refactor the Week 2 Yellow Taxi data ingestion and cleaning script into separate Python modules and reusable functions.

## Structure

```text
Task-1/
├── Readme.md
├── ingestion.py
├── transformation.py
├── validation.py
└── pipeline.py
```

## Modules

### ingestion.py

Contains the `read_taxi_csv()` function.

Responsibilities:

- Read the Yellow Taxi CSV file.
- Use the CSV header.
- Infer the schema.
- Use permissive mode while reading the data.

### transformation.py

Contains the `split_valid_and_rejected()` function.

Responsibilities:

- Check financial columns for negative values.
- Separate valid records from rejected records.
- Return clean and rejected DataFrames.

### validation.py

Contains:

- `find_negative_records()`
- `validate_clean_data()`

The validation checks:

- Negative financial values.
- NULL values in financial columns.

### pipeline.py

The main pipeline:

1. Reads the Yellow Taxi CSV.
2. Separates clean and rejected records.
3. Counts original, valid and rejected records.
4. Checks that no records were lost.
5. Saves rejected records to the quarantine location.
6. Validates the clean dataset.
7. Saves the cleaned dataset as Parquet.

## Task 1 Status

**Completed**

---

# Task 2 - Configuration Management

## Objective

Move application settings and file paths out of the main pipeline and place them in a separate configuration file.

## Structure

```text
Task-2/
├── Readme.md
├── config.py
└── pipeline.py
```

## Configuration

The `config.py` file contains:

- `INPUT_PATH`
- `QUARANTINE_PATH`
- `OUTPUT_PATH`

The pipeline imports these values using:

```python
from config import INPUT_PATH, QUARANTINE_PATH, OUTPUT_PATH
```

This separates configuration from the main processing logic.

## Benefits

- Makes the code easier to maintain.
- Avoids hard-coded paths in the pipeline.
- Allows file locations to be changed without changing the pipeline logic.
- Separates configuration from application processing.

## Task 2 Status

**Completed**

---

# Task 3 - Pytest Unit Tests

## Objective

Write three pytest unit tests for the Yellow Taxi data validation functions.

## Structure

```text
Task-3/
├── Readme.md
└── Test/
    └── test_validation.py
```

## Tests

### 1. test_find_negative_records

Checks that records containing negative financial values are detected correctly.

### 2. test_no_negative_records

Checks that valid financial records are not incorrectly rejected.

### 3. test_validate_clean_data_rejects_nulls

Checks that NULL values in financial columns cause the validation to raise a `ValueError`.

## Test Verification

The tests were executed using:

```bash
python3 -m pytest WEEK_4/Task-3/Test/test_validation.py -v
```

The result was:

```text
3 passed
```

## Task 3 Status

**Completed**

---

# Task 4 - Ruff Linting and Type Hints

## Objective

Add Ruff linting and Python type hints to improve code quality, readability and maintainability.

## Structure

```text
Task-4/
├── Readme.md
└── pyproject.toml
```

## Type Hints

Type hints were added to the pipeline functions.

Examples:

```python
def read_taxi_csv(
    spark: SparkSession,
    file_path: str,
) -> DataFrame:
```

```python
def run_pipeline(spark: SparkSession) -> None:
```

```python
def split_valid_and_rejected(
    df: DataFrame,
) -> tuple[DataFrame, DataFrame]:
```

These type hints make the expected inputs and outputs of functions clear.

## Ruff Configuration

Ruff was configured using `pyproject.toml`:

```toml
[tool.ruff]
line-length = 88

[tool.ruff.lint]
select = ["E", "F", "I"]
```

The selected rules check:

- Python style.
- Common Python errors.
- Import organization.

## Ruff Verification

Ruff was used to check the Task 1 Python modules:

```bash
python3 -m ruff check WEEK_4/Task-1
```

The initial check identified three import-formatting issues.

The issues were automatically fixed using:

```bash
python3 -m ruff check WEEK_4/Task-1 --fix
```

Ruff was then run again:

```bash
python3 -m ruff check WEEK_4/Task-1
```

Final result:

```text
All checks passed!
```

## Task 4 Status

**Completed**

---

# Final Week 4 Structure

```text
WEEK_4/
│
├── Readme.md
│
├── Task-1/
│   ├── Readme.md
│   ├── ingestion.py
│   ├── transformation.py
│   ├── validation.py
│   └── pipeline.py
│
├── Task-2/
│   ├── Read
