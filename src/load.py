import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text 

def get_database_engine():
    load_dotenv()

    user = os.getenv("POSTGRES_USER")
    password = os.getenv("POSTGRES_PASSWORD")
    host = os.getenv("POSTGRES_HOST")
    port = os.getenv("POSTGRES_PORT")
    database = os.getenv("POSTGRES_DB")

    conection_url = (
        f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{database}"
    )

    return create_engine(conection_url)


def create_tables(engine) -> None:
    schema_path = Path("sql/schema.sql")

    with schema_path.open("r", encoding="utf-8") as file:
        schema_sql = file.read()

    with engine.begin() as connection:
        connection.execute(text(schema_sql))


def load_csv_to_table(engine, csv_path: Path, table_name: str) -> None:
    df = pd.read_csv(csv_path)

    df.to_sql(table_name, engine, if_exists="append", index=False)




def load_all() -> None:
    engine = get_database_engine()

    create_tables(engine)

    load_csv_to_table(engine, Path("data/processed/agents.csv"), "agents")
    load_csv_to_table(engine, Path("data/processed/maps.csv"), "maps")
    load_csv_to_table(engine, Path("data/processed/weapons.csv"), "weapons")


if __name__ == "__main__":
    load_all()