def read_log():
    try:
        # Open the log as UTF-8 text
        with open("server_events.txt", encoding="utf-8") as log_file:
            print(log_file.read())
    except FileNotFoundError:
        # Replace the traceback with a clear response
        print("server_events.txt was not found.")

# Run the protected file reader
read_log()