# Airflow Reviews Pipeline

This project processes TikTok Google Play reviews with Apache Airflow and loads the cleaned data into MongoDB.

The environment uses Airflow 3.4.0, Pandas, MongoDB 8.0, Docker Compose, and the Airflow Mongo provider.

## Workflow

The first DAG, `reviews_pipeline`:

1. Waits for the input CSV file with a `FileSensor`.
2. Checks whether the file is empty.
3. Logs a message for an empty file.
4. Processes a non-empty file in a `TaskGroup`:
   - replaces missing values with `-`;
   - sorts reviews by the `at` column;
   - removes unwanted characters from `content`.
5. Updates the `reviews_cleaned_asset` Asset after creating the final CSV.

The second DAG, `reviews_mongo_loader`, is triggered by this Asset and loads the final CSV into MongoDB.

## Project Structure

```text
airflow-lms/
├── dags/
│   ├── reviews_pipeline.py
│   └── reviews_mongo_loader.py
├── images/
│   └── reviews_pipeline_dag.png
├── docker-compose.yaml
├── Dockerfile
├── .env
└── .gitignore
```

## Setup

Requirements:

- Docker Desktop with Docker Compose;
- MongoDB Compass for viewing data and running aggregations.

Create the required local directories:

```powershell
New-Item -ItemType Directory -Force -Path data/input,data/output,logs,config,plugins
```

Place the source file here:

```text
data/input/tiktok_google_play_reviews.csv
```

Build and start the environment:

```powershell
docker compose up --build -d
```

Open Airflow at `http://localhost:8080`.

Create these Airflow Connections:

### File connection

- Connection ID: `fs_default`
- Connection Type: `File (path)`
- Path: `/`

### MongoDB connection

- Connection ID: `mongo_lms`
- Connection Type: `MongoDB`
- Host: `mongodb`
- Port: `27017`
- Extra: `{"ssl": false}`

## Run

Enable both DAGs and manually trigger `reviews_pipeline`.

After `processing.clean_content` succeeds, it updates the Asset. The Asset automatically triggers `reviews_mongo_loader`.

The loader writes documents to:

- Database: `airflow_lms`
- Collection: `reviews`

Each loader run clears this collection and inserts the current CSV data again. This prevents duplicates on repeated runs, but it is a full reload rather than an incremental load.

MongoDB Compass connects to `mongodb://localhost:27017`.

## MongoDB Analysis

The following aggregations were performed in MongoDB Compass:

1. Top five most frequent comments.
2. All reviews where `content` is shorter than five characters.
3. Average `score` for each day, grouped using a MongoDB Date value at midnight UTC.

## DAG Screenshots

### reviews_pipeline

![reviews_pipeline DAG](images/reviews_pipeline_dag.png)

### reviews_mongo_loader

![reviews_mongo_loader DAG](images/reviews_mongo_loader_dag.png)