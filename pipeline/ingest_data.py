import pandas as pd
import click

from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from tqdm import tqdm


# 1. Define data types
dtype = {
    "VendorID": "Int64",
    "passenger_count": "Int64",
    "trip_distance": "float64",
    "RatecodeID": "Int64",
    "store_and_fwd_flag": "string",
    "PULocationID": "Int64",
    "DOLocationID": "Int64",
    "payment_type": "Int64",
    "fare_amount": "float64",
    "extra": "float64",
    "mta_tax": "float64",
    "tip_amount": "float64",
    "tolls_amount": "float64",
    "improvement_surcharge": "float64",
    "total_amount": "float64",
    "congestion_surcharge": "float64"
}

parse_dates = [
    "tpep_pickup_datetime",
    "tpep_dropoff_datetime"
]


# 2. Define command-line parameters
@click.command()
@click.option("--pg-user", default="root")
@click.option("--pg-pass", default="root")
@click.option("--pg-host", default="localhost")
@click.option("--pg-port", default=5432, type=int)
@click.option("--pg-db", default="ny_taxi")
@click.option("--target-table", default="yellow_taxi_trips")
@click.option("--source", default="yellow_tripdata_2021-01.csv.gz")
@click.option("--chunksize", default=100000, type=click.IntRange(min=1))
def run(
    pg_user,
    pg_pass,
    pg_host,
    pg_port,
    pg_db,
    target_table,
    source,
    chunksize
):

    # 3. Connect to PostgreSQL
    engine = create_engine(
        URL.create(
            "postgresql+psycopg",
            username=pg_user,
            password=pg_pass,
            host=pg_host,
            port=pg_port,
            database=pg_db
        )
    )

    # 4. Read data in chunks
    df_iter = pd.read_csv(
        source,
        dtype=dtype,
        parse_dates=parse_dates,
        chunksize=chunksize
    )

    first = True
    total_rows = 0

    # 5. Ingest data
    for df_chunk in tqdm(df_iter):

        if first:
            df_chunk.head(0).to_sql(
                name=target_table,
                con=engine,
                if_exists="replace",
                index=False
            )

            first = False
            print("Table created")

        df_chunk.to_sql(
            name=target_table,
            con=engine,
            if_exists="append",
            index=False
        )

        total_rows += len(df_chunk)

        print("Inserted:", total_rows)

    # 6. Close database connection pool
    engine.dispose()

    print("Ingestion completed:", total_rows)


if __name__ == "__main__":
    run()