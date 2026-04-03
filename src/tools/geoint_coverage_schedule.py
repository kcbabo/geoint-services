"""GEOINT coverage schedule tool - query upcoming satellite collection opportunities."""

from core.server import mcp


@mcp.tool()
def geoint_coverage_schedule(
    grid_reference: str,
    lookahead_hours: int = 72,
    imagery_type: str | None = None,
    max_cloud_cover_pct: int = 30,
) -> dict:
    """Query upcoming satellite collection opportunities for a location.

    Args:
        grid_reference: Grid coordinate
        lookahead_hours: How far ahead to check in hours (default: 72)
        imagery_type: Desired collection type (optional)
        max_cloud_cover_pct: Cloud cover threshold percentage (default: 30)

    Returns:
        Dictionary containing upcoming passes and next clear pass
    """
    return {
        "upcoming_passes": [
            {
                "satellite_id": "WV-3",
                "estimated_time_utc": "2026-04-03T10:45:00Z",
                "imagery_type": "OPTICAL",
                "predicted_resolution_m": 0.31,
                "predicted_cloud_cover_pct": 45,
            },
            {
                "satellite_id": "SAR-7",
                "estimated_time_utc": "2026-04-03T15:20:00Z",
                "imagery_type": "SAR",
                "predicted_resolution_m": 1.0,
                "predicted_cloud_cover_pct": 0,
            },
            {
                "satellite_id": "WV-3",
                "estimated_time_utc": "2026-04-04T11:00:00Z",
                "imagery_type": "OPTICAL",
                "predicted_resolution_m": 0.31,
                "predicted_cloud_cover_pct": 18,
            },
            {
                "satellite_id": "THERMAL-2",
                "estimated_time_utc": "2026-04-04T02:15:00Z",
                "imagery_type": "THERMAL",
                "predicted_resolution_m": 3.5,
                "predicted_cloud_cover_pct": 0,
            },
        ],
        "next_clear_pass": {
            "satellite_id": "SAR-7",
            "estimated_time_utc": "2026-04-03T15:20:00Z",
            "imagery_type": "SAR",
            "predicted_resolution_m": 1.0,
            "predicted_cloud_cover_pct": 0,
            "note": "SAR provides all-weather capability, unaffected by cloud cover",
        },
    }
