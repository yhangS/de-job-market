"""Validate the newest raw jobs partition stored in MinIO."""

import json
import logging
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from minio import Minio


load_dotenv()

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)

MINIO_ENDPOINT = os.getenv("MINIO_ENDPOINT")
MINIO_ACCESS_KEY = os.getenv("MINIO_ACCESS_KEY")
MINIO_SECRET_KEY = os.getenv("MINIO_SECRET_KEY")
BUCKET_NAME = os.getenv("MINIO_BUCKET")
RAW_PREFIX = "raw/jobs/"
RAW_OBJECT_PATTERN = re.compile(
    r"^raw/jobs/ingestion_date=(\d{4}-\d{2}-\d{2})/jobs\.json$"
)
REPORT_FILE = Path(__file__).with_name("report.json")


def create_minio_client() -> Minio:
    """Create a MinIO client from environment variables."""
    config = {
        "MINIO_ENDPOINT": MINIO_ENDPOINT,
        "MINIO_ACCESS_KEY": MINIO_ACCESS_KEY,
        "MINIO_SECRET_KEY": MINIO_SECRET_KEY,
        "MINIO_BUCKET": BUCKET_NAME,
    }
    missing = [name for name, value in config.items() if not value]
    if missing:
        raise RuntimeError(f"Missing environment variables: {', '.join(missing)}")
    return Minio(
        MINIO_ENDPOINT,
        access_key=MINIO_ACCESS_KEY,
        secret_key=MINIO_SECRET_KEY,
        secure=False,
    )


def find_latest_raw_object(client: Minio) -> str:
    """Return jobs.json from the newest ingestion_date partition."""
    candidates: list[tuple[str, str]] = []
    for obj in client.list_objects(BUCKET_NAME, prefix=RAW_PREFIX, recursive=True):
        match = RAW_OBJECT_PATTERN.fullmatch(obj.object_name)
        if match:
            candidates.append((match.group(1), obj.object_name))
    if not candidates:
        raise FileNotFoundError(
            f"No raw jobs partitions found under s3://{BUCKET_NAME}/{RAW_PREFIX}"
        )
    return max(candidates, key=lambda item: item[0])[1]


def load_jobs(client: Minio, object_name: str) -> list[dict[str, Any]]:
    """Read jobs from MinIO without modifying the source object."""
    logger.info("Reading s3://%s/%s", BUCKET_NAME, object_name)
    response = client.get_object(BUCKET_NAME, object_name)
    try:
        jobs = json.load(response)
    finally:
        response.close()
        response.release_conn()
    if not isinstance(jobs, list):
        raise ValueError("Raw jobs JSON must contain a top-level list")
    if any(not isinstance(job, dict) for job in jobs):
        raise ValueError("Every item in raw jobs JSON must be an object")
    return jobs


def is_null(value: Any) -> bool:
    """Treat None and blank strings as null values."""
    return value is None or (isinstance(value, str) and not value.strip())


def has_invalid_salary(job: dict[str, Any]) -> bool:
    """Check that salary_min and salary_max form a non-negative range."""
    salary_min = job.get("salary_min")
    salary_max = job.get("salary_max")
    if (
        isinstance(salary_min, bool)
        or isinstance(salary_max, bool)
        or not isinstance(salary_min, (int, float))
        or not isinstance(salary_max, (int, float))
    ):
        return True
    return salary_min < 0 or salary_max < 0 or salary_min > salary_max


def validate_jobs(jobs: list[dict[str, Any]], source_object: str) -> dict[str, Any]:
    """Calculate the requested data-quality metrics."""
    report: dict[str, Any] = {
        "source_object": source_object,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "record_count": len(jobs),
        "job_id_null": 0,
        "title_null": 0,
        "invalid_salary_range": 0,
        "skills_null": 0,
    }
    for job in jobs:
        if is_null(job.get("job_id")):
            report["job_id_null"] += 1
        if is_null(job.get("title")):
            report["title_null"] += 1
        if has_invalid_salary(job):
            report["invalid_salary_range"] += 1
        skills = job.get("skills")
        if skills is None or skills == [] or (
            isinstance(skills, str) and not skills.strip()
        ):
            report["skills_null"] += 1
    return report


def save_report(report: dict[str, Any]) -> None:
    """Write the quality report locally; the raw object remains untouched."""
    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with REPORT_FILE.open("w", encoding="utf-8") as file:
        json.dump(report, file, ensure_ascii=False, indent=2)
        file.write("\n")
    logger.info("Quality report written to %s", REPORT_FILE)


def main() -> None:
    logger.info("Starting data quality check")
    client = create_minio_client()
    object_name = find_latest_raw_object(client)
    logger.info("Latest raw partition: %s", object_name)
    jobs = load_jobs(client, object_name)
    report = validate_jobs(jobs, object_name)
    save_report(report)
    logger.info("Quality check finished: %s", report)


if __name__ == "__main__":
    main()
