"""GEOINT vehicle classification tool - classify detected vehicles in imagery."""

from core.server import mcp


@mcp.tool()
def geoint_vehicle_classify(
    pass_id: str,
    detection_ids: list[str] | None = None,
) -> dict:
    """Classify detected vehicles in imagery by type, size, and military/civilian status.

    Args:
        pass_id: Imagery pass containing the detections
        detection_ids: Specific detections to classify; if omitted, classifies all

    Returns:
        Dictionary containing classifications and summary counts
    """
    return {
        "classifications": [
            {
                "detection_id": "DET-001",
                "vehicle_class": "ARMORED",
                "vehicle_subtype": "APC/IFV",
                "military_probability": 0.95,
                "confidence": 0.87,
            },
            {
                "detection_id": "DET-002",
                "vehicle_class": "WHEELED",
                "vehicle_subtype": "TRUCK_HEAVY",
                "military_probability": 0.82,
                "confidence": 0.90,
            },
            {
                "detection_id": "DET-003",
                "vehicle_class": "WHEELED",
                "vehicle_subtype": "TRUCK_LIGHT",
                "military_probability": 0.45,
                "confidence": 0.78,
            },
            {
                "detection_id": "DET-004",
                "vehicle_class": "ARMORED",
                "vehicle_subtype": "MBT",
                "military_probability": 0.99,
                "confidence": 0.93,
            },
        ],
        "summary": {
            "ARMORED": 2,
            "WHEELED": 2,
            "total_military_probable": 3,
            "total_civilian_probable": 1,
        },
    }
