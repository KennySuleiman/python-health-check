#!/usr/bin/env python3

def check_service(service):
    result = subprocess.run(
        ["systemctl", "is-active", service],
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        return "RUNNING"
    else:
        return "NOT RUNNING"
# 1. Server information
server_name = "Kenny"
current_user = "keh"

# 2. Disk usage
disk_usage = 2

# 3. Nginx status
nginx_running = True


# 4. Create a function to check disk usage
def check_disk(usage):
    if usage >= 90:
        return "CRITICAL"
    elif usage >= 80:
        return "WARNING"
    else:
        return "HEALTHY"


# 5. Create a function to check Nginx
def check_nginx(status):
    if status:
        return "RUNNING"
    else:
        return "NOT RUNNING"


# 6. Display the health check results
print("===== PYTHON SERVER HEALTH CHECK =====")

print(f"Server: {server_name}")
print(f"User: {current_user}")
services = ["Nginx", "Docker", "SSH", "Cron"]

print("\n===== SERVICE MONITORING =====")

for service in services:
    print(f"Checking service: {service}")

# Call your functions here
print(f"DISK STATUS: {check_disk(disk_usage)}")
print(f"Root disk usage: {disk_usage}%")
print(f"Nginx status: {check_nginx(nginx_running)}")

print("===== HEALTH CHECK COMPLETE =====")
