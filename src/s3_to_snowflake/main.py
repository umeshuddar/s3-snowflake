from .loader import load_dataframe
from .s3_reader import read_table


def main():
    table = "dim_patient"

    df = read_table(table)

    print(df.head())

    load_dataframe(df, table.upper())


if __name__ == "__main__":
    main()