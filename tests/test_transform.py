import pandas as pd

from src.transform import transform_maintenance


def test_transform_maintenance():

    data = {
        "maintenance_id": [5001, 5002, 5003],
        "vehicle_id": [101, 101, 103],
        "maintenance_date": [
            "2026-08-20",
            "2026-08-25",
            "2026-08-26"
        ],
        "maintenance_type": [
            " Oil Change ",
            "Brake Repair",
            " Engine Repair "
        ],
        "cost": [450, 1200, 8500],
        "updated_at": [
            "2026-08-20 10:00:00",
            "2026-08-25 14:00:00",
            "2026-08-26 16:00:00"
        ]
    }

    df = pd.DataFrame(data)

    result = transform_maintenance(df)

    assert result["maintenance_type"].tolist() == [
        "OIL CHANGE",
        "BRAKE REPAIR",
        "ENGINE REPAIR"
    ]

    assert result["cost_category"].astype(str).tolist() == [
        "LOW",
        "MEDIUM",
        "HIGH"
    ]

    assert result["cost"].tolist() == [
        450,
        1200,
        8500
    ]