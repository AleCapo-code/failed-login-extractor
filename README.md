# Failed Login Extractor 🐍

A Python command-line tool for scanning log files, detecting authentication failures, extracting IPv4 addresses, and generating structured JSON reports with summary analytics.

## Features

- Directory scanning for `.log` files
- Keyword matching mode
- Authentication pattern detection mode
- Case-insensitive option
- IPv4 extraction
- JSON reporting
- Summary statistics (per file / per IP)

## Tech Stack

- Python
- argparse (CLI interface)
- pathlib (file system handling)
- re (regex pattern matching)
- JSON (structured reporting)

### Keyword mode

```bash
python3 failed_login_extractor.py --dir logs --keyword failed --ignore-case --json-out reports/out.json
