import pandas as pd
from sqlalchemy import text
from config import engine

RAW_PATH = "data/raw/adult.csv"

COLUMNS = [
    "age", "workclass", "fnlwgt", "education", "education_num",
    "marital_status", "occupation", "relationship", "race", "sex",
    "capital_gain", "capital_loss", "hours_per_week",
    "native_country", "income"
]

def load_and_clean():
    df = pd.read_csv(
        RAW_PATH,
        header=None,
        names=COLUMNS,
        sep=",",
        skipinitialspace=True,
        na_values=["?", ""]
    )


    df = df.dropna()

    int_cols = [
        "age", "fnlwgt", "education_num",
        "capital_gain", "capital_loss", "hours_per_week"
    ]
    df[int_cols] = df[int_cols].astype(int)

    return df


def write_to_db(df: pd.DataFrame):
    with engine.begin() as conn:
        conn.execute(text("DROP TABLE IF EXISTS adult_clean"))

    df.to_sql(
        "adult_clean",
        engine,
        if_exists="replace",
        index=False
    )


if __name__ == "__main__":
    df = load_and_clean()
    write_to_db(df)
    print(f"Loaded {len(df)} rows into adult_clean")
