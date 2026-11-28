# Replace the event file with a known test data set
with open("server_events.txt", "w", encoding="utf-8") as log_file:
    log_file.write("INFO web-1 started\n")
    log_file.write("ERROR db-1 disk full\n")
    log_file.write("WARN cache-1 response slow\n")

# Read the saved events back for verification
with open("server_events.txt", encoding="utf-8") as log_file:
    print(log_file.read(), end="")