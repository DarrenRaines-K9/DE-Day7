import boto3
from sqlalchemy import create_engine
import process_files as pf
import my_logger as ml

# set up environment variables for minio and database
MINIO_URL = "http://localhost:9000"
MINIO_ACCESS_KEY = "minioadmin"
MINIO_SECRET_KEY = "minioadmin"
BUCKET_NAME = "raw"

DB_USER = "myuser"
DB_PASSWORD = "mypassword"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "de"


# database connection string
def get_db_engine():
    engine = create_engine(
        f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )
    return engine


# access minio s3 client
def get_s3_client():
    s3 = boto3.client(
        "s3",
        endpoint_url=MINIO_URL,
        aws_access_key_id=MINIO_ACCESS_KEY,
        aws_secret_access_key=MINIO_SECRET_KEY,
    )
    return s3


# invoke processing functions and main entry point
def main():
    logger.info("setup configurations and connections")
    s3 = get_s3_client()
    engine = get_db_engine()
    logger.info(
        "starting to process files from minio to postgres starting with customers.csv file"
    )
    pf.process_customers(s3, engine)
    logger.info("processing products.json file")
    pf.process_products(s3, engine)
    logger.info("processing sales.parquet file")
    pf.process_sales(s3, engine)


if __name__ == "__main__":
    logger = ml.get_my_logger()
    main()
