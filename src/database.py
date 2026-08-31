import os

from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()


def get_source_engine():
    return create_engine(
        f"postgresql+psycopg://"
        f"{os.getenv('SOURCE_DB_USER')}:"
        f"{os.getenv('SOURCE_DB_PASSWORD')}@"
        f"{os.getenv('SOURCE_DB_HOST')}:"
        f"{os.getenv('SOURCE_DB_PORT')}/"
        f"{os.getenv('SOURCE_DB_NAME')}"
    )


def get_target_engine():
    return create_engine(
        f"postgresql+psycopg://"
        f"{os.getenv('TARGET_DB_USER')}:"
        f"{os.getenv('TARGET_DB_PASSWORD')}@"
        f"{os.getenv('TARGET_DB_HOST')}:"
        f"{os.getenv('TARGET_DB_PORT')}/"
        f"{os.getenv('TARGET_DB_NAME')}"
    )


def test_connections():

    source_engine = get_source_engine()

    with source_engine.connect() as connection:
        print("Connected to source database successfully!")

    target_engine = get_target_engine()

    with target_engine.connect() as connection:
        print("Connected to target database successfully!")


if __name__ == "__main__":
    test_connections()