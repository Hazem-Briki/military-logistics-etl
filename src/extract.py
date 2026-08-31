import pandas as pd
from sqlalchemy import text

from src.database import get_source_engine, get_target_engine


def get_last_successful_run():

    query = text("""
        SELECT last_successful_run
        FROM etl_control
        WHERE pipeline_name = :pipeline_name;
    """)

    engine = get_target_engine()

    with engine.connect() as connection:

        result = connection.execute(
            query,
            {
                "pipeline_name": "maintenance_pipeline"
            }
        ).fetchone()

        if result is None:
            raise ValueError(
                "Pipeline 'maintenance_pipeline' "
                "was not found in etl_control."
            )

        return result[0]


def extract_maintenance():

    last_run = get_last_successful_run()

    print(f"Last successful run: {last_run}")

    query = text("""
        SELECT
            maintenance_id,
            vehicle_id,
            maintenance_date,
            maintenance_type,
            cost,
            updated_at
        FROM maintenance
        WHERE updated_at > :last_run
        ORDER BY updated_at;
    """)

    engine = get_source_engine()

    with engine.connect() as connection:

        df = pd.read_sql(
            query,
            connection,
            params={"last_run": last_run}
        )

    return df


if __name__ == "__main__":

    df = extract_maintenance()

    print("Extracted rows:", len(df))
    print(df)