# Keep the monitoring limits in one easy-to-find place.
WARNING_THRESHOLD = 70
CRITICAL_THRESHOLD = 90


def get_status(disk_usage_percent):
    # Check the most serious condition first.
    if disk_usage_percent >= CRITICAL_THRESHOLD:
        return "critical"
    elif disk_usage_percent >= WARNING_THRESHOLD:
        return "warning"
    else:
        return "healthy"


# Reuse one function for all three status categories.
print("45%:", get_status(45))
print("70%:", get_status(70))
print("90%:", get_status(90))