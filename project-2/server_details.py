# Connect each server name to its disk usage percentage.
disk_usage_by_server = {
    "web-01": 45,
    "db-01": 91,
    "cache-01": 68,
    "worker-01": 76,
}

# Replace the old reading with a newer disk measurement.
disk_usage_by_server["cache-01"] = 72
print("cache-01 disk usage:", disk_usage_by_server["cache-01"], "%")

# Read another value by using its matching key.
web_disk_usage = disk_usage_by_server["web-01"]
print("web-01 disk usage:", web_disk_usage, "%")