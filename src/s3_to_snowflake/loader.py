from snowflake.connector.pandas_tools import write_pandas

from .snowflake import get_connection


def load_dataframe(df, table_name: str):
    conn = get_connection()

    try:
        success, chunks, rows, _ = write_pandas(
            conn=conn,
            df=df,
            table_name=table_name,
            auto_create_table=True,
            overwrite=False,
        )

        print(f"Success: {success}")
        print(f"Rows loaded: {rows}")
        print(f"Chunks: {chunks}")

    finally:
        conn.close()