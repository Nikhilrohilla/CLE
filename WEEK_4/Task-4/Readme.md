# Week 4 - Task 4: Ruff Linting and Type Hints

## Objective

Add Ruff linting and Python type hints to improve code quality, readability, and maintainability.

## Type Hints

Type hints were added to the Yellow Taxi pipeline functions.

Examples include:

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

The type hints make it clear what type of data each function expects and returns.

## Ruff Configuration

Ruff was installed and configured using `pyproject.toml`.

The configuration is:

```toml
[tool.ruff]
line-length = 88

[tool.ruff.lint]
select = ["E", "F", "I"]
```

The selected Ruff rules check Python style, common errors, and import organization.

## Ruff Check

Ruff was used to check the Task 1 Python modules:

```bash
python3 -m ruff check WEEK_4/Task-1
```

The initial Ruff check identified three import-formatting issues.

The issues were automatically fixed using:

```bash
python3 -m ruff check WEEK_4/Task-1 --fix
```

The Ruff check was then run again:

```bash
python3 -m ruff check WEEK_4/Task-1
```

Final result:

```text
All checks passed!
```

## Files Checked

Ruff was applied to:

- `Task-1/ingestion.py`
- `Task-1/transformation.py`
- `Task-1/validation.py`
- `Task-1/pipeline.py`

## Result

The Week 4 project now includes:

- Python type hints.
- Ruff linting.
- Ruff configuration.
- Organized imports.
- Code-quality checks.

## Task Status

**Task 4: Completed**
