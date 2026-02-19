# Failed Login Extractor 🐍

A Python CLI tool that scans log files and extracts authentication failures into structured JSON reports.

## Features

- Directory scanning for `.log` files
- Keyword matching mode
- Authentication pattern detection mode
- Case-insensitive option
- IPv4 extraction
- JSON reporting
- Summary statistics (per file / per IP)

## Usage

### Keyword mode

```bash
python3 failed_login_extractor.py --dir logs --keyword failed --ignore-case --json-out reports/out.json
