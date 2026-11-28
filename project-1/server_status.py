server_name = "db-02"
environment = "staging"
main_total = 200
main_used = 125
backup_total = 100
backup_used = 40

total_space = main_total + backup_total
used_space = main_used + backup_used
free_space = total_space - used_space
over_limit = used_space > 150

print("SERVER STATUS")
print(f"Server: {server_name.upper()}")
print(f"Environment: {environment.lower()}")
print(f"Disk: {used_space} GB used, {free_space} GB free")
print(f"Over 150 GB used: {over_limit}")