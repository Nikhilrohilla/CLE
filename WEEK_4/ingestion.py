from pyspark.sql import DataFrame, SparkSession


def read_taxi_csv(
    spark: SparkSession,
    file_path: str,
) -> DataFrame:
    """Read the Yellow Taxi CSV file."""

    df = (
        spark.read
        .option("header", "true")
        .option("inferSchema", "true")
        .option("mode", "PERMISSIVE")
        .csv(file_path)
    )

    return df
