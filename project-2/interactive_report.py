# Import the standard tool for reading the current date and time.
from datetime import datetime

# Keep the status thresholds consistent with the main report.
WARNING_THRESHOLD = 70
CRITICAL_THRESHOLD = 90


def get_status(disk_usage_percent):
    # Return the status for one validated percentage.
    if disk_usage_percent >= CRITICAL_THRESHOLD:
        return "critical"
    elif disk_usage_percent >= WARNING_THRESHOLD:
        return "warning"
    else:
        return "healthy"


# Ask for a server name and a disk reading.
server_name = input("Server name: ")

try:
    disk_usage_percent = int(input("Disk usage percent: "))
except ValueError:
    # Handle text that cannot become a whole number.
    print("Please enter a whole number from 0 to 100.")
else:
    # Reject numbers that cannot represent a percentage.
    if 0 <= disk_usage_percent <= 100:
        status = get_status(disk_usage_percent)
        checked_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        report_line = f"{checked_at} | {server_name} - {disk_usage_percent}% - {status}"
        print(report_line)

        # Save the report and close the file automatically.
        with open("server_report.txt", "w", encoding="utf-8") as report_file:
            report_file.write(report_line + "\n")

        print("Saved server_report.txt")
    else:
        print("Please enter a number from 0 to 100.")