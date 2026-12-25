# Mini SIEM – Log Monitoring and Threat Detection

## 1. Project Overview
Mini SIEM is a simple cybersecurity project that monitors authentication logs, detects suspicious login activities, and displays security alerts through a Streamlit dashboard.

## 2. Project Objective
The main objective is to identify suspicious login patterns, especially repeated failed login attempts from the same IP address.

## 3. Technologies Used
- Python
- Streamlit
- SQLite
- Pandas
- Arch Linux

## 4. Project Features
- Reads authentication log files.
- Extracts timestamps, usernames, IP addresses, and login status.
- Detects repeated failed login attempts.
- Generates HIGH severity alerts for suspicious activity.
- Stores alerts in an SQLite database.
- Displays security information using a Streamlit dashboard.
- Shows alerts by IP address using a bar chart.
- Displays severity summary.

## 5. Detection Logic
The project checks authentication logs for repeated failed login attempts.

**Detection Rule:** If an IP address generates 4 or more failed login attempts within 60 seconds, the system generates a HIGH severity alert.

## 6. Project Structure
```text
Mini-SIEM/
├── database/
│   └── siem.db
├── logs/
│   └── auth.log
├── screenshots/
├── src/
│   ├── log_analyzer.py
│   └── dashboard.py
├── README.md
└── .venv/
```

## 7. How to Run the Project

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Run the log analyzer:

```bash
python src/log_analyzer.py
```

Run the dashboard:

```bash
streamlit run src/dashboard.py
```

## 8. Dashboard Information
The dashboard displays:
- Total Alerts
- Suspicious IPs
- Failed Attempts
- Security Alerts Table
- Alerts by IP Bar Chart
- Severity Summary

## 9. Learning Outcomes
Through this project, I learned:
- Authentication log analysis.
- Basic threat detection techniques.
- Python programming for cybersecurity.
- SQLite database operations.
- Building dashboards using Streamlit.
- Identifying suspicious login activities.

## 10. Project Limitations
- Currently uses sample authentication log data.
- Alerts indicate suspicious activity and do not confirm an actual attack.
- The system does not automatically block suspicious IP addresses.

## 11. Conclusion
This Mini SIEM project demonstrates basic security log monitoring and suspicious login detection using Python, SQLite, and Streamlit.