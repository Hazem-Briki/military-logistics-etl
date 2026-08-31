import pandas as pd


def transform_maintenance(df: pd.DataFrame) -> pd.DataFrame:

    if df.empty:
        return df

    df = df.copy()

    df["maintenance_type"] = (
        df["maintenance_type"]
        .str.strip()
        .str.upper()
    )

    df["cost"] = pd.to_numeric(
        df["cost"],
        errors="coerce"
    )

    if df["cost"].isna().any():
        raise ValueError("Invalid maintenance cost found.")

    df["cost_category"] = pd.cut(
        df["cost"],
        bins=[-float("inf"), 1000, 5000, float("inf")],
        labels=["LOW", "MEDIUM", "HIGH"],
        right=False
    )

    df["processed_at"] = pd.Timestamp.now()

    return df


if __name__ == "__main__":

    from src.extract import extract_maintenance

    df = extract_maintenance()

    print("\n--- EXTRACTED DATA ---")
    print(df)

    transformed_df = transform_maintenance(df)

    print("\n--- TRANSFORMED DATA ---")
    print(transformed_df)