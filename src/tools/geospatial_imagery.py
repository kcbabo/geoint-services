"""Geospatial imagery retrieval tool - retrieve and analyze satellite/aerial imagery."""

from core.server import mcp


@mcp.tool()
def geospatial_imagery(
    grid_reference: str,
    time_range_hours: int = 48,
    imagery_type: str = "ALL",
    min_resolution_m: float | None = None,
) -> dict:
    """Retrieve and analyze satellite/aerial imagery for a given location and time window.

    Args:
        grid_reference: Grid coordinate or bounding box
        time_range_hours: Lookback window for available passes in hours (default: 48)
        imagery_type: OPTICAL, SAR, THERMAL, MULTISPECTRAL, ALL (default: ALL)
        min_resolution_m: Minimum ground sample distance in meters (optional)

    Returns:
        Dictionary containing satellite passes, auto-detected objects, and total passes
    """
    return {
        "passes": [
            {
                "pass_id": "SAT-PASS-20260401-0915",
                "timestamp_utc": "2026-04-01T09:15:00Z",
                "satellite_id": "WV-3",
                "resolution_m": 0.31,
                "cloud_cover_pct": 12,
                "imagery_type": "OPTICAL",
            },
            {
                "pass_id": "SAT-PASS-20260401-2130",
                "timestamp_utc": "2026-04-01T21:30:00Z",
                "satellite_id": "SAR-7",
                "resolution_m": 1.0,
                "cloud_cover_pct": 0,
                "imagery_type": "SAR",
            },
            {
                "pass_id": "SAT-PASS-20260402-0340",
                "timestamp_utc": "2026-04-02T03:40:00Z",
                "satellite_id": "THERMAL-2",
                "resolution_m": 3.5,
                "cloud_cover_pct": 0,
                "imagery_type": "THERMAL",
            },
        ],
        "detections": [
            {
                "object_type": "VEHICLE_CONVOY",
                "count": 8,
                "grid_reference": f"{grid_reference}-NW",
                "confidence": 0.89,
                "pass_id": "SAT-PASS-20260401-0915",
            },
            {
                "object_type": "STRUCTURE_NEW",
                "count": 2,
                "grid_reference": f"{grid_reference}-SE",
                "confidence": 0.76,
                "pass_id": "SAT-PASS-20260401-0915",
            },
            {
                "object_type": "HEAT_SIGNATURE",
                "count": 3,
                "grid_reference": f"{grid_reference}-CENTER",
                "confidence": 0.82,
                "pass_id": "SAT-PASS-20260402-0340",
            },
        ],
        "total_passes": 3,
    }
