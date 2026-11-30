from pyspark.sql import DataFrame
from pyspark.sql import functions as F

from validation import FINANCIAL_COLUMNS


def split_valid_and_rejected(
    df: DataFrame,
) -> tuple[DataFrame, DataFrame]:
    """Separate valid records from rejected records."""

    condition = None

    for column in FINANCIAL_COLUMNS:
        current_condition = F.col(column) < 0

        if condition is None:
            condition = current_condition
        else:
            condition = condition | current_condition

    rejected_df = df.filter(condition)
    clean_df = df.filter(~condition)

    return clean_df, rejected_df
