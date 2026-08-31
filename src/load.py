import pandas as pd
from sqlalchemy import text

from src.database import get_target_engine


def load_maintenance(df: pd.DataFrame):

    if df.empty:
        print("No data to load.")
        return None

    engine = get_target_engine()

    try:
        with engine.begin() as connection:

            for _, row in df.iterrows():

                query = text("""
                    INSERT INTO maintenance (
                        maintenance_id,
                        vehicle_id,
                        maintenance_date,
                        maintenance_type,
                        cost,
                        cost_category,
                        processed_at
                    )
                    VALUES (
                        :maintenance_id,
                        :vehicle_id,
                        :maintenance_date,
                        :maintenance_type,
                        :cost,
                        :cost_category,
                        :processed_at
                    )

                    ON CONFLICT (maintenance_id)
                    DO UPDATE SET
                        vehicle_id = EXCLUDED.vehicle_id,
                        maintenance_date = EXCLUDED.maintenance_date,
                        maintenance_type = EXCLUDED.maintenance_type,
                        cost = EXCLUDED.cost,
                        cost_category = EXCLUDED.cost_category,
                        processed_at = EXCLUDED.processed_at;
                """)

                connection.execute(
                    query,
                    {
                        "maintenance_id": int(row["maintenance_id"]),
                        "vehicle_id": int(row["vehicle_id"]),
                        "maintenance_date": row["maintenance_date"],
                        "maintenance_type": row["maintenance_type"],
                        "cost": float(row["cost"]),
                        "cost_category": str(row["cost_category"]),
                        "processed_at": row["processed_at"],
                    }
                )

            # Get the latest source timestamp
            latest_updated_at = df["updated_at"].max()

            # Update watermark
            connection.execute(
                text("""
                    UPDATE etl_control
                    SET last_successful_run = :latest_updated_at
                    WHERE pipeline_name = :pipeline_name;
                """),
                {
                    "latest_updated_at": latest_updated_at,
                    "pipeline_name": "maintenance_pipeline",
                }
            )

        print(f"Loaded {len(df)} rows successfully.")
        print(f"Watermark updated to: {latest_updated_at}")

        return latest_updated_at

    except Exception:
        print("Load failed.")
        raise


if __name__ == "__main__":

    from src.extract import extract_maintenance
    from src.transform import transform_maintenance

    df = extract_maintenance()

    transformed_df = transform_maintenance(df)

    load_maintenance(transformed_df)