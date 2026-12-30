import os
from datetime import datetime, timezone
from airflow.sdk import dag, task, Asset
from airflow.providers.standard.sensors.filesystem import FileSensor
from airflow.providers.standard.operators.bash import BashOperator
from airflow.providers.standard.operators.empty import EmptyOperator
from airflow.utils.task_group import TaskGroup
import pandas as pd
import unicodedata

def keep_text_and_punctuation(text):
    cleaned = []

    for char in str(text):
        category = unicodedata.category(char)[0]

        if category in {"L", "M", "N", "P"} or char.isspace():
            cleaned.append(char)

    return "".join(cleaned)

reviews_cleaned_asset = Asset(
    "file:///opt/airflow/data/output/reviews_cleaned.csv"
)

@dag(
    dag_id="reviews_pipeline",
    start_date=datetime(2026, 1, 1, tzinfo=timezone.utc),
    schedule=None,
    catchup=False,
)
def reviews_pipeline():
    wait_for_reviews_file = FileSensor(
        task_id="wait_for_reviews_file",
        filepath="/opt/airflow/data/input/tiktok_google_play_reviews.csv",
        poke_interval=30,
        timeout=600,
        mode="reschedule",
    )
    
    @task.branch
    def check_if_empty():
        file_path = "/opt/airflow/data/input/tiktok_google_play_reviews.csv"

        if os.path.getsize(file_path) == 0:
            return "log_empty_file"

        return "process_reviews"

    check_file = check_if_empty()

    log_empty_file = BashOperator(
        task_id="log_empty_file",
        bash_command='echo "The file is empty"',
    )

    process_reviews = EmptyOperator(
        task_id="process_reviews",
    )
    with TaskGroup(group_id="processing") as processing:
        @task
        def replace_nulls():
            df = pd.read_csv("/opt/airflow/data/input/tiktok_google_play_reviews.csv")
            df = df.fillna("-")
            df.to_csv("/opt/airflow/data/output/reviews_nulls_replaced.csv", index=False)
            return "/opt/airflow/data/output/reviews_nulls_replaced.csv"
        replace_nulls_task = replace_nulls()

        @task
        def sort_by_created_date(input_path):
            df = pd.read_csv(input_path)
            df["at"] = pd.to_datetime(df["at"])
            df = df.sort_values("at", ascending=True)

            output_path = "/opt/airflow/data/output/reviews_sorted.csv"

            df.to_csv(output_path, index=False)
            return output_path

        sort_by_created_date_task = sort_by_created_date(replace_nulls_task)

        @task(outlets=[reviews_cleaned_asset])
        def clean_content(input_path):
            df = pd.read_csv(input_path)
            df["content"] = df["content"].apply(keep_text_and_punctuation)
            df["content"] = df["content"].str.strip().replace("", "-")

            output_path = "/opt/airflow/data/output/reviews_cleaned.csv"

            df.to_csv(output_path, index=False)
            return output_path

        clean_content_task = clean_content(sort_by_created_date_task)

    wait_for_reviews_file >> check_file
    check_file >> [log_empty_file, process_reviews]
    process_reviews >> replace_nulls_task  


reviews_pipeline()