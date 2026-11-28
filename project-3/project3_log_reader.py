def classify_event(log_line):
    # Return the matching level at the start of the line
    for level in ("INFO", "WARN", "ERROR"):
        if log_line.startswith(level):
            return level

    # Preserve unexpected lines under a neutral label
    return "OTHER"

def read_log(file_name):
    # Try a fixed number of times without a manual counter
    for attempt in range(1, 4):
        print("Read attempt", attempt)

        try:
            # Return all lines after the first successful read
            with open(file_name, encoding="utf-8") as log_file:
                return list(log_file)
        except FileNotFoundError:
            print(file_name, "was not found.")

    # Signal that every read attempt failed
    return None

def count_events(log_lines):
    # Keep all supported event totals in one dictionary
    event_counts = {"INFO": 0, "WARN": 0, "ERROR": 0}

    for log_line in log_lines:
        event_level = classify_event(log_line)

        # Update only levels included in the report
        if event_level in event_counts:
            event_counts[event_level] = event_counts[event_level] + 1

        print("Checked:", log_line.strip())

    return event_counts

def write_report(event_counts):
    # Calculate the complete event total from the dictionary
    total_events = sum(event_counts.values())

    # Align every event level in a readable report
    report = (
        "===== Server Report =====\n"
        f"Total Events   : {total_events}\n"
        f"Info Events    : {event_counts['INFO']}\n"
        f"Warning Events : {event_counts['WARN']}\n"
        f"Error Events   : {event_counts['ERROR']}\n"
        "=========================\n"
    )

    with open("summary_report.txt", "w", encoding="utf-8") as report_file:
        report_file.write(report)

    print(report, end="")

def main():
    # Stop cleanly if every read attempt fails
    log_lines = read_log("server_events.txt")
    if log_lines is None:
        return

    # Pass the event dictionary to the report writer
    event_counts = count_events(log_lines)
    write_report(event_counts)

# Run the workflow only when this file starts directly
if __name__ == "__main__":
    main()