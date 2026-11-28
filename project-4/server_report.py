import os
import sys

import psutil

# Keep shared report settings in one place
OUTPUT_FILE = "server_report.txt"
CHECKS = ["cpu", "memory", "disk"]
DEFAULT_DISK_PATH = os.path.abspath(os.sep)

def read_limits(limits_filename):
    # Convert each key=value row into a checked percentage
    limits = {}
    with open(limits_filename, "r", encoding="utf-8") as limits_file:
        for line in limits_file:
            metric_name, limit_text = line.strip().split("=")
            limit_value = int(limit_text)

            # Reject percentages outside the possible range
            if limit_value < 0 or limit_value > 100:
                raise ValueError

            limits[metric_name] = limit_value
    return limits

def get_metrics(disk_path):
    # Collect one live percentage for each monitored resource
    return {
        "cpu": psutil.cpu_percent(interval=1),
        "memory": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage(disk_path).percent,
    }

def build_report(limits, metrics, disk_path):
    # Start with a title, measured path, and healthy assumption
    report_lines = ["LOCAL SERVER HEALTH REPORT", f"Disk path: {disk_path}"]
    overall_status = "HEALTHY"

    # Change the overall state if any metric reaches its limit
    for metric_name in CHECKS:
        metric_value = metrics[metric_name]
        if metric_value >= limits[metric_name]:
            status = "Over limit"
            overall_status = "WARNING"
        else:
            status = "Within limit"
        report_lines.append(
            f"{metric_name.upper()}: {metric_value:.1f}% - {status}"
        )

    # Add one summary after all metric checks finish
    report_lines.append(f"Overall: {overall_status}")
    return report_lines

def save_report(report_lines):
    # Write one report entry per line
    with open(OUTPUT_FILE, "w", encoding="utf-8") as report_file:
        for report_line in report_lines:
            report_file.write(report_line + "\n")

def get_input_paths():
    # Stop safely before reading a missing filename argument
    if len(sys.argv) < 2:
        print("Please provide a limits filename.")
        return None

    # Resolve the required file and optional disk path
    limits_filename = sys.argv[1]
    disk_path = (
        os.path.abspath(sys.argv[2])
        if len(sys.argv) > 2
        else DEFAULT_DISK_PATH
    )

    # Reject paths that cannot be used by the workflow
    if not os.path.exists(limits_filename):
        print("Limits file not found.")
        return None
    if not os.path.exists(disk_path):
        print("Disk path not found.")
        return None

    return limits_filename, disk_path

def main():
    # Stop when path validation has already printed a helpful message
    input_paths = get_input_paths()
    if input_paths is None:
        return

    limits_filename, disk_path = input_paths

    try:
        # Run the report pipeline in its required order
        limits = read_limits(limits_filename)
        metrics = get_metrics(disk_path)
        report_lines = build_report(limits, metrics, disk_path)
        save_report(report_lines)
        print("Report saved to server_report.txt")
    except (ValueError, KeyError):
        print("Limits must include cpu, memory, and disk as numbers from 0 to 100.")
    except OSError as error:
        print(f"Could not read a file or disk path: {error}")

if __name__ == "__main__":
    main()