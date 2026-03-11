# Failed Login Extractor 🐍

A Python CLI tool for scanning authentication log files, detecting failed login attempts and brute-force patterns, extracting attacker IPs, and generating structured JSON reports — the kind of tool that should have existed in every SOC I worked in.

## Features

- 📁 **Directory scanning** — recursively scans folders for `.log` files
- 🔍 **Keyword mode** — flexible keyword matching for any log format
- 🔐 **Auth pattern detection** — targets authentication failure signatures specifically
- 🔠 **Case-insensitive option** — catches inconsistent log formatting
- 🌐 **IPv4 extraction** — automatically pulls attacker IPs from matched lines
- 📊 **JSON reporting** — structured output ready for ingestion or documentation
- 📈 **Summary analytics** — per-file and per-IP statistics at a glance


## Tech Stack
| Component | Tool |
|---|---|
| Language | Python 3 |
| CLI Interface | `argparse` |
| File System | `pathlib` |
| Pattern Matching | `re` (regex) |
| Output Format | JSON |

No external dependencies. Runs anywhere Python 3 runs.

## Installation

```bash
git clone https://github.com/AleCapo-code/failed-login-extractor.git
cd failed-login-extractor
```

### Keyword mode

Scan logs for any custom keyword (flexible, works with any log format):

```bash
python3 failed_login_extractor.py --dir logs/ --keyword "failed" --ignore-case --json-out reports/output.json
```

### Auth Pattern Mode
Target known authentication failure signatures:

```bash
python3 failed_login_extractor.py --dir logs/ --auth-patterns --json-out reports/output.json
```

### Arguments

| Argument | Description |
|---|---|
| `--dir` | Directory to scan for `.log` files |
| `--keyword` | Custom keyword to match against log lines |
| `--auth-patterns` | Use built-in authentication failure patterns |
| `--ignore-case` | Case-insensitive matching |
| `--json-out` | Path for JSON report output |

---

## Sample Output

```json
{
  "summary": {
    "total_files_scanned": 3,
    "total_matches": 47,
    "unique_ips": 12
  },
  "per_file": {
    "auth.log": {
      "matches": 31,
      "ips": ["192.168.1.105", "10.0.0.44"]
    }
  },
  "per_ip": {
    "192.168.1.105": 28,
    "10.0.0.44": 3
  }
}
```

---
## Real-World Use Cases

- **SOC Triage** — quickly identify brute-force sources before escalating
- **Incident Response** — extract attacker IPs for blocklist or threat intel lookup
- **Log Auditing** — run against archived logs to surface historical attack patterns
- **SIEM Gap Coverage** — use when your SIEM drops context and you need to pivot manually (we've all been there)

- ---

## License

MIT License — use it, modify it, make it yours.

