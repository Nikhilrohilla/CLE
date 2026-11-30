from pyspark.sql import DataFrame
from pyspark.sql import functions as F


FINANCIAL_COLUMNS = [
    "fare_amount",
    "extra",
    "mta_tax",
    "tip_amount",
    "tolls_amount",
    "improvement_surcharge",
    "total_amount",
]


def find_negative_records(df: DataFrame) -> DataFrame:
    """Find records with negative financial values."""

    condition = None

    for column in FINANCIAL_COLUMNS:
        current_condition = F.col(column) < 0

        if condition is None:
            condition = current_condition
        else:
            condition = condition | current_condition

    return df.filter(condition)
