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


def validate_clean_data(df: DataFrame) -> None:
    """Validate the cleaned dataset."""

    negative_records = find_negative_records(df)

    remaining_negative = negative_records.count()

    null_checks = (
        df.select(
            [
                F.sum(
                    F.when(F.col(column).isNull(), 1).otherwise(0)
                ).alias(column)
                for column in FINANCIAL_COLUMNS
            ]
        )
        .collect()[0]
        .asDict()
    )

    if remaining_negative > 0:
        raise ValueError(
            "Negative financial values still exist!"
        )

    if any(count > 0 for count in null_checks.values()):
        raise ValueError(
            "Null financial values still exist!"
        )

    print("All financial validation checks passed!")
