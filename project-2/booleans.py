# Store the server facts that we want to check.
server_is_online = True
disk_usage_percent = 82
disk_limit_percent = 80

# Compare the facts to create new Boolean results.
disk_is_over_limit = disk_usage_percent > disk_limit_percent
disk_is_full = disk_usage_percent == 100
server_is_offline = server_is_online != True

# Display each result with a clear label.
print("Server online:", server_is_online)
print("Disk over limit:", disk_is_over_limit)
print("Disk full:", disk_is_full)
print("Server offline:", server_is_offline)