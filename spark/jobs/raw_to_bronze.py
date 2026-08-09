import logging

from pyspark.sql import SparkSession
from pyspark.sql.functions import current_date


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

logger = logging.getLogger(__name__)


def main():

    logger.info(
        "Starting Spark job"
    )


    spark = (
        SparkSession
        .builder
        .appName(
            "RawToBronze"
        )
        .getOrCreate()
    )


    input_path = (
        "data/raw/jobs.json"
    )


    output_path = (
        "data/bronze/jobs"
    )


    logger.info(
        f"Reading {input_path}"
    )


    df = (
        spark
        .read
        .json(input_path)
    )


    logger.info(
        f"Input count: {df.count()}"
    )


    df.printSchema()


    bronze_df = (
        df
        .withColumn(
            "processed_date",
            current_date()
        )
    )


    (
        bronze_df
        .write
        .mode("overwrite")
        .partitionBy(
            "processed_date"
        )
        .parquet(
            output_path
        )
    )


    logger.info(
        "Bronze write completed"
    )


    spark.stop()



if __name__ == "__main__":

    main()
