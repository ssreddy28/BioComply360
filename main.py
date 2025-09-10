
import os
os.environ["USER_AGENT"] = "BioComply360/1.0"
from agents.iso_sources import extract_iso_summary
from agents.mitigation_planner import suggest_mitigation
from agents.report_generator import generate_report
# main.py
# -*- coding: utf-8 -*-
import os

def read_file(filepath):
    """Reads a text file with UTF-8 encoding and handles BOM if present."""
    try:
        with open(filepath, "r", encoding="utf-8-sig") as f:
            return f.read()
    except Exception as e:
        print(f" Error reading {filepath}: {e}")
        return ""

def detect_gaps(sop_text, iso_summary):
    """
    Compares ISO summary requirements against SOP content.
    Returns a list of missing elements.
    """
    gaps = []
    for line in iso_summary.split("\n"):
        line = line.strip("-.").strip()
        if line and line.lower() not in sop_text.lower():
            gaps.append(f". {line}")
    return "\n".join(gaps)

def main():
    # File paths
    sop_path = "data/customer_docs/sample_sop.txt"
    iso_path = "data/iso_standards/iso_summary.txt"

    # Read files
    sop_text = read_file(sop_path)
    url = "https://www.iso.org/sectors/health/biotechnology"
    iso_summary = extract_iso_summary(url)

    # Detect gaps
    gap_response = detect_gaps(sop_text, iso_summary)
    gaps = [g.strip("-.") for g in gap_response.split("\n") if g.strip()]

    # Print results
    #print(" Gaps Detected:")
    #for gap in gaps:
        #print(f". {gap}")

    # Suggest mitigations for each gap
    mitigations = [suggest_mitigation(gap) for gap in gaps]

    # Placeholder risks (implement your own risk analysis if needed)
    risks = ["Potential compliance risk" for _ in gaps]

    # Generate and print the report
    report = generate_report(gaps, risks, mitigations)
    #print(report)
    # Ensure the reports directory exists
    report_dir = "data/reports"
    os.makedirs(report_dir, exist_ok=True)
    report_path = os.path.join(report_dir, "compliance_report.txt")

    # Write the report to file (overwrites every run)
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report)

    print(f"Report generated and saved to {report_path}")

if __name__ == "__main__":
    main()