# Keep every server name in one ordered list.
server_names = ["web-01", "api-01", "db-01"]

# Add a new server and remove one that is retired.
server_names.append("cache-01")
server_names.remove("api-01")

# Display the updated group.
print(server_names)