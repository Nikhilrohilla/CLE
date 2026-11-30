from pyspark.sql import SparkSession

from ingestion import read_taxi_csv
from transformation import split_valid_and_rejected
from validation import validate_clean_data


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


def run_pipeline(spark: SparkSession) -> None:
    """Run the Yellow Taxi data pipeline."""

    # Read CSV
    df = read_taxi_csv(
        spark,
        INPUT_PATH,
    )

    print("CSV successfully loaded!")

    # Split clean and rejected records
    clean_df, rejected_df = split_valid_and_rejected(df)

    # Count records
    original_count = df.count()
    clean_count = clean_df.count()
    rejected_count = rejected_df.count()

    print("DATA QUALITY SUMMARY")
    print("--------------------")
    print("Original records:", original_count)
    print("Rejected records:", rejected_count)
    print("Valid records:", clean_count)

    # Check that no records were lost
    if clean_count + rejected_count != original_count:
        raise ValueError("Record reconciliation failed.")

    # Save rejected records
    rejected_df.write \
        .mode("overwrite") \
        .parquet(QUARANTINE_PATH)

    print("Rejected records saved!")

    # Validate clean records
    validate_clean_data(clean_df)

    # Save clean records
    clean_df.write \
        .mode("overwrite") \
        .parquet(OUTPUT_PATH)

    print("Clean dataset saved!")


if __name__ == "__main__":
    spark = (
        SparkSession.builder
        .appName("YellowTaxiPipeline")
        .getOrCreate()
    )

    try:
        run_pipeline(spark)
    finally:
        spark.stop()
