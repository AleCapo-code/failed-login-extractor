import argparse
from pathlib import Path
import json
from datetime import datetime, UTC
import re

parser = argparse.ArgumentParser()
matches =[]
ip_re = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")


AUTH_PATTERNS = [
    "failed password",
    "failed login",
    "authentication failure",
    "invalid user",
    "failed to authenticate",
]

auth_res = [(p, re.compile(p, re.IGNORECASE)) for p in AUTH_PATTERNS]

parser.add_argument("--dir", required=True, help="Directory to scan")
parser.add_argument("--keyword", help="Keyword to search (used in keyword mode)")
parser.add_argument(
    "--mode",
    choices=["keyword", "auth"],
    default="keyword",
    help="keyword = simple contains match, auth = failed-login patterns"
)
parser.add_argument("--ignore-case",action="store_true", help= "Enable case-insensitive matching")
parser.add_argument("--json-out", required=True, help="Output JSON path")

args=parser.parse_args()

if args.mode == "keyword" and not args.keyword:
    parser.error("--keyword is required when --mode keyword")


def extract_ip(text: str) -> str | None:
    m = ip_re.search(text)
    return m.group(0) if m else None

log_dir = Path(args.dir)
if not log_dir.exists() or not log_dir.is_dir():
    print("Directory not found")
    raise SystemExit

log_files = list(log_dir.glob("*.log"))
if not log_files:
    print("No .log files found in directory")
    raise SystemExit



for file_path in log_files:
    lines = file_path.read_text(errors="replace").splitlines()

    for idx, line in enumerate(lines, start=1):
        if args.mode == "auth":
            matched_pattern = None
            for pat_text, pat_re in auth_res:
                if pat_re.search(line):
                    matched_pattern = pat_text
                    break
            hit = matched_pattern is not None

        else:
            if args.ignore_case:
                hit = args.keyword.lower() in line.lower()
            else:
                hit = args.keyword in line
            
        if hit:
            ip = extract_ip(line)
            matches.append({
                "file": file_path.name,
                "matched_pattern": matched_pattern if args.mode == "auth" else None,
                "auth_patterns": AUTH_PATTERNS if args.mode == "auth" else None,
                "line_number": idx,
                "ip": ip,
                "line": line
            })

per_file = {}
per_ip = {}

for m in matches:
    per_file[m["file"]] = per_file.get(m["file"], 0) + 1
    if m["ip"]:
        per_ip[m["ip"]] = per_ip.get(m["ip"], 0) + 1


report = {
    "generated_at": datetime.now(UTC).isoformat(),
    "scanned_files": [p.name for p in log_files],
    "scanned_directory": args.dir,
    "mode": args.mode,
    "keyword": args.keyword,
    "ignore_case": args.ignore_case,
    "match_count": len(matches),
    "matches": matches,
    "summary": {
        "matches_per_file": per_file,
        "matches_per_ip": per_ip,
    },
}

if args.json_out:
    out_path = Path(args.json_out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
