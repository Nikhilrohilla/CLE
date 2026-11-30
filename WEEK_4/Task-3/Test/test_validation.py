import sys
from pathlib import Path

import pytest
from pyspark.sql import SparkSession
from pyspark.sql.types import DoubleType, StructField, StructType


# Allow the test file to use the validation module from Task-1
TASK_1_PATH = Path(__file__).resolve().parents[2] / "Task-1"
sys.path.insert(0, str(TASK_1_PATH))

from validation import find_negative_records, validate_clean_data


@pytest.fixture(scope="module")
def spark() -> SparkSession:
    """Create a Spark session for testing."""
    return (
        SparkSession.builder
        .master("local[2]")
        .appName("YellowTaxiTests")
        .getOrCreate()
    )


@pytest.fixture
def schema() -> StructType:
    """Create the schema used by the test data."""
    return StructType(
        [
            StructField("fare_amount", DoubleType(), True),
            StructField("extra", DoubleType(), True),
            StructField("mta_tax", DoubleType(), True),
            StructField("tip_amount", DoubleType(), True),
            StructField("tolls_amount", DoubleType(), True),
            StructField("improvement_surcharge", DoubleType(), True),
            StructField("total_amount", DoubleType(), True),
        ]
    )


def test_find_negative_records(spark, schema):
    """Test that negative financial records are detected."""

    data = [
        (-10.0, 0.5, 0.5, 1.0, 0.0, 0.3, -8.0),
        (10.0, 0.5, 0.5, 1.0, 0.0, 0.3, 12.3),
    ]

    df = spark.createDataFrame(data, schema)

    result = find_negative_records(df)

    assert result.count() == 1


def test_no_negative_records(spark, schema):
    """Test that valid financial records are not rejected."""

    data = [
        (10.0, 0.5, 0.5, 1.0, 0.0, 0.3, 12.3),
        (20.0, 0.5, 0.5, 2.0, 1.0, 0.3, 24.3),
    ]

    df = spark.createDataFrame(data, schema)

    result = find_negative_records(df)

    assert result.count() == 0


def test_validate_clean_data_rejects_nulls(spark, schema):
    """Test that NULL financial values cause validation to fail."""

    data = [
        (10.0, 0.5, None, 1.0, 0.0, 0.3, 12.3),
    ]

    df = spark.createDataFrame(data, schema)

    with pytest.raises(ValueError):
        validate_clean_data(df)
