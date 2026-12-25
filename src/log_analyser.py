import sqlite3
from pathlib import Path
from datetime import datetime, timedelta
db_file = Path(__file__).resolve().parent.parent / "database" / "siem.db"

conn = sqlite3.connect(db_file)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS alerts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source_ip TEXT,
    failed_attempts INTEGER,
    alert_time TEXT,
    description TEXT
)
""")

conn.commit()

log_file = Path(__file__).resolve().parent.parent / "logs" / "auth.log"

with open(log_file, "r") as file:
    logs = file.readlines()

failed_count = 0
failed_by_ip = {}

print("===== MINI SIEM LOG MONITOR =====")

for log in logs:
    print(log.strip())

    if "status=FAILED" in log:
        parts = log.split()

        # Extract timestamp
        timestamp = datetime.strptime(
            parts[0] + " " + parts[1],
            "%Y-%m-%d %H:%M:%S"
        )

        # Extract IP address
        ip = ""

        for item in parts:
            if item.startswith("ip="):
                ip = item.split("=")[1]

        failed_count += 1

        if ip:
            failed_by_ip.setdefault(ip, []).append(timestamp)

print("\n===== LOGIN ANALYSIS =====")
print("Total failed logins:", failed_count)

print("\n===== SECURITY ALERTS =====")


for ip, times in failed_by_ip.items():

    times.sort()
    alert_generated = False

    for start in range(len(times)):
        count = 0

        for end in range(start, len(times)):
            if times[end] - times[start] <= timedelta(seconds=60):
                count += 1
            else:
                break

        if count >= 4:
            print("ALERT: Suspicious activity detected!")
            print("Source IP:", ip)
            print("Failed attempts within 60 seconds:", count)

            cursor.execute("""
                INSERT INTO alerts
                (source_ip, failed_attempts, alert_time, description)
                VALUES (?, ?, ?, ?)
            """, (
                ip,
                count,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "Repeated failed login attempts"
            ))

            conn.commit()
            alert_generated = True
            break

    if not alert_generated:
        print("No suspicious activity from:", ip)

print("\n===== SCAN COMPLETED =====")
print("\n===== SAVED ALERTS =====")

cursor.execute("SELECT * FROM alerts")

for row in cursor.fetchall():
    print(row)
conn.close()
