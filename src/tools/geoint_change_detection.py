"""GEOINT change detection tool - compare imagery from two time periods."""

from core.server import mcp


@mcp.tool()
def geoint_change_detection(
    grid_reference: str,
    baseline_pass_id: str,
    current_pass_id: str,
    sensitivity: str = "MEDIUM",
) -> dict:
    """Compare imagery from two time periods to identify changes at a location.

    Args:
        grid_reference: Grid coordinate or bounding box
        baseline_pass_id: Earlier imagery pass for comparison
        current_pass_id: Later imagery pass for comparison
        sensitivity: LOW, MEDIUM, HIGH (default: MEDIUM)

    Returns:
        Dictionary containing detected changes and overall change score
    """
    return {
        "changes": [
            {
                "change_type": "NEW_CONSTRUCTION",
                "grid_reference": f"{grid_reference}-NE",
                "area_sq_m": 450.0,
                "confidence": 0.88,
                "description": "New earthwork berms and revetments detected, consistent with defensive positions",
            },
            {
                "change_type": "VEHICLE_ACCUMULATION",
                "grid_reference": f"{grid_reference}-SW",
                "area_sq_m": 1200.0,
                "confidence": 0.91,
                "description": "Significant increase in vehicle count at staging area, from ~4 to ~15 vehicles",
            },
            {
                "change_type": "VEGETATION_CLEARANCE",
                "grid_reference": f"{grid_reference}-CENTER",
                "area_sq_m": 800.0,
                "confidence": 0.73,
                "description": "Tree line partially cleared along road axis, possible fields of fire preparation",
            },
        ],
        "change_score": 0.76,
    }
