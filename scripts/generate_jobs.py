"""
function: This script generates mock job data and saves it to a JSON file.

"""
import json
import random
import logging
from datetime import datetime, timedelta
from pathlib import Path


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

logger = logging.getLogger(__name__)


OUTPUT_PATH = Path(
    "data/raw/jobs.json"
)


JOB_TITLES = [
    "Data Engineer",
    "Analytics Engineer",
    "BI Engineer",
    "Data Analyst",
    "Machine Learning Engineer"
]


COMPANIES = [
    "BMW",
    "Siemens",
    "Bosch",
    "SAP",
    "Mercedes-Benz",
    "Zalando",
    "Delivery Hero"
]


LOCATIONS = [
    "Berlin",
    "Munich",
    "Hamburg",
    "Frankfurt",
    "Cologne",
    "Stuttgart"
]


SKILLS = [
    "Python",
    "SQL",
    "Spark",
    "AWS",
    "Azure",
    "GCP",
    "dbt",
    "Snowflake",
    "Kafka",
    "Airflow",
    "Docker",
    "Kubernetes"
]


REMOTE_TYPES = [
    "remote",
    "hybrid",
    "onsite"
]


def generate_jobs(num_jobs=1000):

    logger.info(
        f"Generating {num_jobs} jobs"
    )

    jobs = []


    for i in range(num_jobs):

        posted_date = (
            datetime.today()
            -
            timedelta(
                days=random.randint(0,365)
            )
        )


        job = {

            "job_id": f"JOB_{i+1:06d}",

            "title":
                random.choice(JOB_TITLES),

            "company":
                random.choice(COMPANIES),

            "location":
                random.choice(LOCATIONS),


            "salary_min":
                random.randint(
                    450,
                    700
                )*100,


            "salary_max":
                random.randint(
                    700,
                    1200
                )*100,


            "remote_type":
                random.choice(
                    REMOTE_TYPES
                ),


            "skills":
                random.sample(
                    SKILLS,
                    random.randint(2,6)
                ),


            "posted_date":
                posted_date.strftime(
                    "%Y-%m-%d"
                ),


            "source":
                "mock_generator",

            "ingestion_time":
                datetime.now().isoformat()
        }


        jobs.append(job)


    return jobs



def save_jobs(jobs):

    OUTPUT_PATH.parent.mkdir(
        exist_ok=True
    )


    with open(
        OUTPUT_PATH,
        "w",
        encoding="utf-8"
    ) as f:

        for job in jobs:
            f.write(
                json.dumps(
                    job,
                    ensure_ascii=False
                )
                + "\n"
            )


    logger.info(
        f"Saved {len(jobs)} jobs to {OUTPUT_PATH}"
    )



if __name__ == "__main__":


    jobs = generate_jobs(
        num_jobs=10000
    )


    save_jobs(jobs)