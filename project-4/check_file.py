import os
import sys

def main():
    # Stop safely when the filename argument is missing
    if len(sys.argv) < 2:
        print("Please provide a filename.")
        return

    # Read the supplied path after confirming it exists
    filename = sys.argv[1]

    # Report whether the supplied path exists
    if os.path.exists(filename):
        print(f"Found: {filename}")
    else:
        print(f"Missing: {filename}")

main()