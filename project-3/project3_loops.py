# Store the servers that need a health check
servers = ["web-1", "cache-1", "db-1"]

# Run the same check once for each server
for server in servers:
    print("Checking", server)

# Run three retry-style checks without a manual counter
for attempt in range(1, 4):
    print("Server check", attempt)