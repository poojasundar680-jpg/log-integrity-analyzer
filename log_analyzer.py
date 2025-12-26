# ---------- FUNCTIONS FIRST ----------
from report import generate_report

def check_integrity(logs):
    print("\n--- Integrity Check ---")
    for line in logs:
        if len(line.strip()) < 10:
            print("⚠ Suspicious / Incomplete log entry detected:", line.strip())


def detect_anomalies(logs):
    print("\n--- Anomaly Detection ---")
    for line in logs:
        if "ERROR" in line or "FAILED" in line or "UNAUTHORIZED" in line:
            print("🚨 Anomaly detected:", line.strip())


# ---------- MAIN PROGRAM ----------

file_path = input("Enter log file path: ")

try:
    with open(file_path, "r") as file:
        logs = file.readlines()

    print("\n--- Log Entries ---")
    for line in logs:
        print(line.strip())

    check_integrity(logs)
    detect_anomalies(logs)
    generate_report(logs)

except FileNotFoundError:
    print("Log file not found!")
