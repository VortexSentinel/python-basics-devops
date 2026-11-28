# Keep the monitoring limits shared by every server.
WARNING_THRESHOLD = 70
CRITICAL_THRESHOLD = 90


def get_status(disk_usage_percent):
    # Return one label from the supplied disk percentage.
    if disk_usage_percent >= CRITICAL_THRESHOLD:
        return "critical"
    elif disk_usage_percent >= WARNING_THRESHOLD:
        return "warning"
    else:
        return "healthy"


# Store the latest disk percentage for each server.
disk_usage_by_server = {
    "web-01": 45,
    "db-01": 91,
    "cache-01": 72,
    "worker-01": 76,
}

# Start one counter for each possible status.
healthy_count = 0
warning_count = 0
critical_count = 0

# Process each server and count the returned status.
for server_name in disk_usage_by_server:
    disk_usage_percent = disk_usage_by_server[server_name]
    status = get_status(disk_usage_percent)
    print(server_name, "-", disk_usage_percent, "% -", status)

    if status == "critical":
        critical_count += 1
    elif status == "warning":
        warning_count += 1
    else:
        healthy_count += 1

# Display the totals after every server is processed.
print("Healthy servers:", healthy_count)
print("Warning servers:", warning_count)
print("Critical servers:", critical_count)