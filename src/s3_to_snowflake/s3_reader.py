import awswrangler as wr

from .config import settings


def read_table(table_name: str):
    path = f"s3://{settings.bucket}/{settings.gold_prefix}{table_name}/"

    print(f"Reading {path}")

    df = wr.s3.read_parquet(path)

    return df