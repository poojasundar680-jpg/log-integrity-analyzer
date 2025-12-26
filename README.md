# Log Integrity & Anomaly Analyzer

## Description
This is a custom digital forensic tool developed using Python.  
The tool analyzes system log files to check integrity issues, detect anomalies, and generate a forensic report.

## Features
- Reads system log files
- Detects incomplete or suspicious log entries
- Identifies anomalies such as ERROR, FAILED, and UNAUTHORIZED access
- Generates a forensic investigation report

## Technology Used
- Python 3
- Visual Studio Code
- GitHub

## Project Structure
log-integrity-analyzer/
├── log_analyzer.py
├── anomaly_detector.py
├── report.py
├── forensic_report.txt
├── sample_logs/
│   └── system.log
└── README.md

## How to Run
1. Open terminal in the project folder
2. Run the command:
   python log_analyzer.py
3. Enter the log file path when prompted

## Output
- Console output showing log entries and anomalies
- forensic_report.txt containing forensic analysis results

## Academic Use
This tool is developed for educational purposes as part of the Digital Forensics course.
