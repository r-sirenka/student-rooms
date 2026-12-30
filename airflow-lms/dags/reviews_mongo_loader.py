from datetime import datetime, timezone
from airflow.sdk import dag, task, Asset
import pandas as pd
from airflow.providers.mongo.hooks.mongo import MongoHook

reviews_cleaned_asset = Asset(
    "file:///opt/airflow/data/output/reviews_cleaned.csv"
)

@dag(
    dag_id="reviews_mongo_loader",
    start_date=datetime(2026, 1, 1, tzinfo=timezone.utc),
    schedule=[reviews_cleaned_asset],
    catchup=False,
)
def reviews_mongo_loader():
    @task
    def load_reviews_to_mongo():
        df = pd.read_csv("/opt/airflow/data/output/reviews_cleaned.csv")
        documents = df.to_dict(orient="records")
        hook = MongoHook(mongo_conn_id="mongo_lms")

        hook.delete_many(
            mongo_collection="reviews",
            filter_doc={},
            mongo_db="airflow_lms",
        )

        hook.insert_many(
            mongo_collection="reviews",
            docs=documents,
            mongo_db="airflow_lms", 
        )
    
    load_reviews_to_mongo()    

reviews_mongo_loader()