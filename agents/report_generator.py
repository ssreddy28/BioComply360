def generate_report(gaps, risks, mitigations):
    report = "# Biotechnology Compliance Report\n\n"
    report += "| Issue | Gap | Risk | Mitigation |\n"
    report += "|-------|-----|------|------------|\n"
    for i, (gap, risk, mitigation) in enumerate(zip(gaps, risks, mitigations), 1):
        # Replace newlines in mitigation with <br> for Markdown readability
        mitigation_md = mitigation.replace('\n', '<br>')
        gap_md = gap.replace('\n', '<br>')
        risk_md = risk.replace('\n', '<br>')
        report += f"| {i} | {gap_md} | {risk_md} | {mitigation_md} |\n"
    return report