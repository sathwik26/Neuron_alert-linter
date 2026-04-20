# Prometheus Alert Linter

## Overview
This CLI tool analyzes Prometheus alerting rules and detects common quality issues that lead to noisy, unreliable, or hard-to-debug alerts.

## Features
- Detects missing metadata (summary, description, runbook)
- Identifies aggressive alerting (low or missing `for`)
- Flags overly broad expressions
- Validates severity labels
- Detects duplicate alert names
- Checks severity consistency with alert naming

## Design Decisions

### 1. Modular Check System
Each check is implemented as an independent class. This makes the system:
- Easy to extend
- Easy to test
- Clean separation of concerns

### 2. Heuristic-Based Analysis
Instead of fully parsing PromQL (which is complex), I used heuristic checks:
- Faster to implement
- Covers most real-world issues
- Tradeoff: less precise but more practical

### 3. CLI Simplicity
Used Python argparse for simplicity and portability.

## Tradeoffs
- Did not implement full PromQL parsing
- Limited cross-alert analysis
- Duration parsing is basic (only seconds supported)

## Future Improvements
- Full PromQL parser integration
- JSON output mode
- Alert grouping and dependency analysis
- Integration with CI/CD pipelines

## How to Run

```bash
python main.py examples/sample_rules.yaml