def check_server(server):
    # Show which machine is being inspected
    print("Checking", server)

    # Return a result that other code can reuse
    return "OK"

# Call the function with a specific server name
result = check_server("web-1")
print("Result:", result)