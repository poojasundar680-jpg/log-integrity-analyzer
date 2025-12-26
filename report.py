def generate_report(logs):
    with open("forensic_report.txt", "w") as report:
        report.write("FORENSIC LOG ANALYSIS REPORT\n")
        report.write("=" * 40 + "\n\n")

        report.write(f"Total Log Entries: {len(logs)}\n\n")

        report.write("Detected Anomalies:\n")
        for line in logs:
            if "ERROR" in line or "FAILED" in line or "UNAUTHORIZED" in line:
                report.write(line)

    print("\n📄 Forensic report generated: forensic_report.txt")
