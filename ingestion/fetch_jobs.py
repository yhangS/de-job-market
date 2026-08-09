"""
Function: This script fetches the jobs.json file from the local data/raw directory and uploads it to a MinIO bucket, organizing it by ingestion date.
"""
from datetime import datetime
import logging
from pathlib import Path

from dotenv import load_dotenv
from minio import Minio
import os


# load environment variables
load_dotenv()


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

logger = logging.getLogger(__name__)


# MinIO config

today = datetime.now().strftime("%Y-%m-%d")
# today = '2026-08-07'

MINIO_ENDPOINT = os.getenv(
    "MINIO_ENDPOINT"
)

MINIO_ACCESS_KEY = os.getenv(
    "MINIO_ACCESS_KEY"
)

MINIO_SECRET_KEY = os.getenv(
    "MINIO_SECRET_KEY"
)

BUCKET_NAME = os.getenv(
    "MINIO_BUCKET"
)


LOCAL_FILE = Path(
    "data/raw/jobs.json"
)


MINIO_OBJECT = (
    "raw/jobs/"
    f"ingestion_date={today}/"
    f"jobs.json"
)



def create_minio_client():

    client = Minio(
        MINIO_ENDPOINT,
        access_key=MINIO_ACCESS_KEY,
        secret_key=MINIO_SECRET_KEY,
        secure=False
    )

    return client



def upload_file():

    client = create_minio_client()


    # check bucket

    if not client.bucket_exists(
        BUCKET_NAME
    ):

        logger.info(
            f"Creating bucket {BUCKET_NAME}"
        )

        client.make_bucket(
            BUCKET_NAME
        )


    logger.info(
        f"Uploading {LOCAL_FILE}"
    )


    client.fput_object(
        BUCKET_NAME,
        MINIO_OBJECT,
        str(LOCAL_FILE)
    )


    logger.info(
        "Upload completed"
    )



def main():

    logger.info(
        "Start ingestion"
    )


    upload_file()


    logger.info(
        "Ingestion finished"
    )



if __name__ == "__main__":

    main()
