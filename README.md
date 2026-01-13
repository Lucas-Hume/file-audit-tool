File Audit & Reporting Tool

A Python-based file auditing utility that scans directories for files matching configurable criteria (age, extension), optionally moves them, and generates a structured audit report.

This project focuses on real-world automation, logging, CLI tooling, and clean program architecture.

 Features

Scan directories for files by:

File extension(s)

Age (in days)

Optional dry run mode (no file changes)

File movement with logging

JSON audit report generation

Command-line interface (CLI)

Verbose output option for visibility

Configurable paths and thresholds

 Architecture
file-audit-tool/
│
├── main.py          # CLI entry point
├── scanner.py       # File scanning & moving logic
├── reporter.py      # Report generation & persistence
├── config.py        # Configuration defaults
├── audit_report.json
├── logs/
│   └── audit_log_scan.txt
└── README.md

Installation
git clone https://github.com/yourusername/file-audit-tool.git
cd file-audit-tool
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt


(If no external deps, say so explicitly.)

Usage

Basic scan:

python main.py


Dry run:

python main.py --dry-run


Custom file age & extension:

python main.py --days 14 --ext .html


Verbose output:

python main.py --verbose

 Output

Logs: logs/audit_log_scan.txt

Report: audit_report.json

The JSON report can later be extended to:

CSV / Excel export

PDF summaries

Dashboard ingestion

 Why this project exists

This tool was built to demonstrate:

File system automation

CLI argument handling

Separation of concerns

Defensive programming

Logging & reporting

Production-style project structure

Status

Feature complete.
Future improvements are tracked but not actively developed.