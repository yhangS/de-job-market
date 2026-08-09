# Germany Job Market Analytics Platform

## 1. Project Overview

Germany Job Market Analytics Platform is an end-to-end modern data warehouse project.

The goal is to build a data platform that collects, processes, models, and analyzes job market data in Germany, especially for Data Engineer related positions.

The platform follows modern data engineering architecture principles:

- Data Lake
- ETL / ELT Pipeline
- Workflow Orchestration
- Data Warehouse Modeling
- Analytics Dashboard


## 2. Business Questions

This project aims to answer:

1. Which cities in Germany have the most Data Engineer jobs?
2. What technical skills are most frequently required?
3. How does demand change over time?
4. What are the differences between job titles?
   - Data Engineer
   - Analytics Engineer
   - BI Engineer
5. What percentage of jobs support remote work?
6. What technologies are most valuable for Data Engineers in Germany?


# 3. Architecture Overview


```
                    Data Sources

          Job APIs / Websites / CSV Files

                         |
                         |

                 Data Ingestion

                    Python

                         |
                         |

                    Data Lake

                 MinIO (S3)

                         |
                         |

                Data Processing

                   PySpark

                         |
                         |

                  Data Warehouse

                 PostgreSQL

                         |
                         |

                Data Transformation

                      dbt

                         |
                         |

                  Data Mart Layer

                         |
                         |

              Analytics Dashboard

              Metabase / Superset

                         |
                         |

             Notification & Monitoring

                 Telegram / Email

```


# 4. Technology Stack


## Infrastructure

| Component | Technology |
|---|---|
| Cloud Platform | Oracle Cloud |
| Operating System | Ubuntu |
| Containerization | Docker |
| Container Management | Docker Compose |
| Version Control | Git + GitHub |


## Data Ingestion

| Component | Technology |
|---|---|
| Programming Language | Python |
| API Request | Requests |
| Web Parsing | BeautifulSoup / Playwright |
| Data Format | JSON / CSV |


## Data Lake

| Component | Technology |
|---|---|
| Object Storage | MinIO |
| Storage Format | Parquet |


## Data Processing

| Component | Technology |
|---|---|
| Distributed Processing | Apache Spark |
| Language | PySpark |


## Data Warehouse

| Component | Technology |
|---|---|
| Database | PostgreSQL |
| Modeling Tool | dbt |


## Workflow Orchestration

| Component | Technology |
|---|---|
| Scheduler | Apache Airflow |


## Analytics

| Component | Technology |
|---|---|
| Dashboard | Metabase / Apache Superset |
| Notification | Telegram Bot |


# 5. Data Architecture


The project follows a modern data lakehouse architecture.


## Layer 1: Raw Layer

Purpose:

Store original source data without modification.


Example:

```
raw/jobs/date=2026-08-08/jobs.json
```


Data:

- Original JSON
- Original CSV
- Source metadata



## Layer 2: Bronze Layer

Purpose:

Convert raw data into structured format.


Example:

```
bronze_jobs
```


Operations:

- Schema normalization
- Data type conversion
- Basic validation



## Layer 3: Silver Layer

Purpose:

Clean and prepare analytical data.


Operations:

- Remove duplicates
- Standardize location
- Normalize skills
- Clean salary information


Example:

```
silver_jobs
silver_job_skills
```


## Layer 4: Gold Layer

Purpose:

Create business-ready data models.


Example:

```
fact_job_posting

dim_company

dim_location

dim_skill

mart_job_market_daily
```


# 6. Data Model


## Fact Table


### fact_job_posting

Contains job posting events.


Fields:

```
job_id
company_id
location_id
posted_date
salary_min
salary_max
remote_type
source
```



## Dimension Tables


### dim_company

Company information.


### dim_location

Location information.


### dim_skill

Technology skill information.



Example:

```
             dim_company

                  |

                  |

dim_location ---- fact_job_posting ---- dim_skill

                  |

                  |

              dim_date

```


# 7. Data Pipeline


Daily pipeline:


```
Airflow DAG

     |

     |

Extract Job Data

     |

     |

Store Raw Data

     |

     |

Spark Transformation

     |

     |

Load Warehouse

     |

     |

dbt Modeling

     |

     |

Data Quality Check

     |

     |

Update Dashboard

     |

     |

Send Notification

```



# 8. Project Structure


```
de-job-market/

├── README.md
│
├── docs/
│   ├── architecture.md
│   ├── data_model.md
│   └── requirements.md
│
├── ingestion/
│   ├── sources/
│   └── fetch_jobs.py
│
├── airflow/
│   └── dags/
│
├── spark/
│   └── jobs/
│
├── dbt/
│   └── models/
│
├── sql/
│
├── dashboard/
│
├── docker-compose.yml
│
└── scripts/

```


# 9. Development Roadmap


## Phase 1 - Infrastructure

Goal:

Build the development environment.


Tasks:

- Setup Oracle Cloud
- Install Docker
- Deploy PostgreSQL
- Deploy MinIO


---


## Phase 2 - Data Collection


Tasks:

- Select data sources
- Build Python ingestion scripts
- Store raw data


---


## Phase 3 - Data Processing


Tasks:

- Develop Spark ETL jobs
- Clean job data
- Generate Parquet files


---


## Phase 4 - Data Warehouse


Tasks:

- Design PostgreSQL schema
- Develop dbt models
- Build fact and dimension tables


---


## Phase 5 - Automation


Tasks:

- Create Airflow DAG
- Schedule daily pipeline
- Add retry mechanism
- Add Telegram notification


---


## Phase 6 - Analytics


Tasks:

Build dashboards:

- Job distribution by city
- Top required skills
- Remote job percentage
- Job trend analysis
- Salary analysis


# 10. Final Goal


Build a production-style modern data platform demonstrating:

- Cloud infrastructure
- Data Engineering workflow
- ETL / ELT pipeline
- Data Lake design
- Data Warehouse modeling
- Workflow orchestration
- Analytics engineering


This project demonstrates practical skills for a Data Engineer role.


## Raw Data Format

Raw Layer uses JSON Lines format.

Reason:

- Spark distributed processing friendly
- One record per line
- Easy partition processing
- Common in data lake ingestion

Example:

{"id":1,"name":"job1"}
{"id":2,"name":"job2"}