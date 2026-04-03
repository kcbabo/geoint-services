# geoint-services

Geospatial intelligence and satellite imagery analysis MCP tool server for the kagent GDC demo.

## Tools

- **geospatial-imagery** - Retrieve and analyze satellite/aerial imagery
- **geoint-change-detection** - Compare imagery from two time periods to identify changes
- **geoint-vehicle-classify** - Classify detected vehicles by type and military/civilian status
- **geoint-terrain-analysis** - Analyze terrain features including elevation, vegetation, and trafficability
- **geoint-thermal-analysis** - Analyze thermal/infrared imagery for heat signatures
- **geoint-structure-identify** - Identify and classify built structures in imagery
- **geoint-coverage-schedule** - Query upcoming satellite collection opportunities

## Usage

```bash
# Stdio mode (default)
python src/main.py

# HTTP mode
python src/main.py --transport http --host 0.0.0.0 --port 3000
```

## Docker

```bash
docker buildx build --platform linux/amd64,linux/arm64 -t docker.io/kcbabo/geoint-services:0.1.0 --push .
```
