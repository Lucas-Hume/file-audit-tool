import datetime, json, os
import logging


def generate_report(scan_results):
    summary = {
        "timestamp": datetime.datetime.now().isoformat(),
        'scanned_files_log': scan_results,
        'total_files_scanned': len(scan_results),
        'by_extension': {},
        'total_size_bytes':0
        
        }
    
    for item in scan_results:
        ext= item["extension"]
        summary['by_extension'].setdefault(ext, 0)
        summary['by_extension'][ext] += 1
        summary['total_size_bytes'] += item['size_bytes']
    return summary

def save_report(report):
    reports_dir = os.path.join(os.path.dirname(__file__), "..", "reports")
    os.makedirs(reports_dir, exist_ok=True)
    report_file = os.path.join(reports_dir, "audit_report.json")
    with open(report_file, "w") as f:
        json.dump(report, f, indent=4)
        logging.info(f"Report saved to {report_file}")
    return report_file
