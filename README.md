# internal-data

Internal data feeds MCP tool server for the kagent GDC demo — signals, supply chain events, trend analysis, and entity resolution.

## Tools

- **signal-query** - Search and retrieve data signals including current pricing, forward curves, and volume
- **supply-disruption-monitor** - Track active supply chain disruptions, logistics closures, and policy changes
- **trend-analysis** - Identify and analyze value trends, seasonal patterns, and cross-subject correlations
- **entity-resolver** - Cross-reference producers, distributors, venues, and external partners
- **report-template-gen** - Generate structured research report templates

## Usage

```bash
# Stdio mode (default)
python src/main.py

# HTTP mode
python src/main.py --transport http --host 0.0.0.0 --port 3000
```

## Docker

```bash
docker buildx build --platform linux/amd64,linux/arm64 -t docker.io/kcbabo/internal-data:0.1.0 --push .
```
