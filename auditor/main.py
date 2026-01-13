from scanner import scan_files
from reporter import generate_report, save_report
import logging, argparse
from config import TARGET_DIR

# Argument parser for command-line options

def parse_args():
    parser = argparse.ArgumentParser(
        description="File Audit & Cleanup Tool"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Simulate the audit without moving any files.",
    )

    parser.add_argument(
        "--days",
        type=int,
        default=None,
        help="Override the days threshold for auditing files.",
    )

    parser.add_argument(
        "--extensions",
        type=str,
        nargs="+",
        default=None,
        help="File extensions to audit (e.g., .html .txt).",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose logging output.",
    )
    

    return parser.parse_args()

#MAIN FUNCTION

def main():
    args= parse_args()
    logging.info("=== File audit started ===")

    #override parameters if nothing provided

    scan_results = scan_files(
    override_days=args.days,
    override_extensions=args.extensions,
    dry_run=args.dry_run,
    verbose=args.verbose
    )
    if not scan_results:
        logging.info("No files found matching criteria.")
        return
    
    report= generate_report(scan_results)

    save_report(report)
    logging.info("File audit completed.")
    print(f"report saved to {save_report(report)}")
    print(args)

if __name__ == "__main__":
    main()
