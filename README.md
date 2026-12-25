# Mini SIEM – Log Monitoring and Threat Detection

## 1. Project Overview

Mini SIEM is a Python-based cybersecurity project designed to monitor authentication logs and detect suspicious login activities.

It identifies repeated failed login attempts from the same IP address and generates security alerts. These alerts are displayed through a Streamlit dashboard.

## 2. Project Objectives

- Monitor authentication logs.
- Identify repeated failed login attempts.
- Detect suspicious IP addresses.
- Generate security alerts.
- Visualize security information through a dashboard.

## 3. Technologies Used

- Python
- SQLite
- Streamlit
- Pandas
- Arch Linux
- Git and GitHub

## 4. Key Features

- Reads sample authentication log files.
- Extracts timestamps, usernames, IP addresses, and login status.
- Detects repeated failed login attempts.
- Generates HIGH severity alerts for suspicious login patterns.
- Stores alert information in an SQLite database.
- Displays security information using a Streamlit dashboard.
- Provides an IP-based bar chart and severity summary.

## 5. Detection Logic

The system analyzes authentication logs and checks for repeated failed login attempts.

**Detection Rule:** If an IP address generates 4 or more failed login attempts within 60 seconds, the system generates a HIGH severity alert.

This alert indicates suspicious activity and does not necessarily confirm an actual cyberattack.

## 6. Project Structure

```text
Mini-SIEM/
├── database/
│   └── siem.db
├── logs/
│   └── auth.log
├── screenshots/
├── src/
│   ├── dashboard.py
│   └── log_analyser.py
├── .gitignore
└── README.md
```

## 7. How to Run the Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/akilanshanmugam447-stack/Mini-SIEM.git
cd Mini-SIEM
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Activate the Environment

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux:**

```bash
source .venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install streamlit pandas
```

### Step 5: Run the Log Analyzer

```bash
python src/log_analyser.py
```

### Step 6: Start the Dashboard

```bash
streamlit run src/dashboard.py
```

Open the local URL displayed in the terminal to view the dashboard.

## 8. Dashboard Components

The dashboard displays:

- Total Alerts
- Suspicious IPs
- Failed Attempts
- Security Alerts Table
- Alerts by IP Bar Chart
- Severity Summary

## 9. Project Limitations

- Uses sample authentication logs for testing.
- Detection rules are basic and illustrative.
- Generated alerts require human investigation.
- Does not automatically block suspicious IP addresses.

## 10. Learning Outcomes

Through this project, I learned:

- Basic SIEM concepts.
- Authentication log analysis.
- Python-based log parsing.
- Suspicious login detection.
- SQLite database operations.
- Streamlit dashboard development.
- Git and GitHub version control.

## 11. Author

**Akilan**

Cybersecurity Internship Project
