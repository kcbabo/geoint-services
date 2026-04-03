"""GEOINT thermal analysis tool - analyze thermal/infrared imagery for heat signatures."""

from core.server import mcp


@mcp.tool()
def geoint_thermal_analysis(
    pass_id: str,
    grid_reference: str,
    threshold_delta_c: float = 5.0,
) -> dict:
    """Analyze thermal/infrared imagery to detect heat signatures and activity patterns.

    Args:
        pass_id: Thermal imagery pass ID
        grid_reference: Grid coordinate or bounding box
        threshold_delta_c: Minimum temperature differential to flag in Celsius (default: 5.0)

    Returns:
        Dictionary containing hotspots and activity assessment
    """
    return {
        "hotspots": [
            {
                "grid_reference": f"{grid_reference}-NW",
                "temp_delta_c": 18.3,
                "area_sq_m": 120.0,
                "probable_source": "Vehicle engines (multiple, recently operated)",
                "confidence": 0.92,
            },
            {
                "grid_reference": f"{grid_reference}-CENTER",
                "temp_delta_c": 8.7,
                "area_sq_m": 45.0,
                "probable_source": "Generator or HVAC system",
                "confidence": 0.78,
            },
            {
                "grid_reference": f"{grid_reference}-SE",
                "temp_delta_c": 6.2,
                "area_sq_m": 200.0,
                "probable_source": "Recently disturbed earth (possible excavation)",
                "confidence": 0.65,
            },
        ],
        "activity_assessment": "Thermal analysis indicates active vehicle operations at the NW area with multiple engines warm within the past 2 hours. A steady heat source at the center suggests a field installation with power generation. The SE anomaly may indicate recent earthmoving or construction activity. Overall thermal signature pattern is consistent with an active temporary military position.",
    }
