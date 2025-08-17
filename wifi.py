import subprocess
# Get saved wifi profiles
command = ["netsh", "wlan", "show", "profiles"]
output = subprocess.check_output(command, encoding="utf-8")
profiles = []
for line in output.split("\n"):
    if "All User Profile" in line:
        profile = line.split(":")[1].strip()
        profiles.append(profile)
for profile in profiles:
    command = ["netsh", "wlan", "show", "profile", profile, "key=clear"]
    result = subprocess.check_output(command, encoding="utf-8")

    password = None
    for line in result.split("\n"):
        if "Key Content" in line:
            password = line.split(":")[1].strip()

    print(f"Profile: {profile}")
    if password:
        print(f"Password: {password}")
    else:
        print("Password: NOT FOUND or protected")
    print("-" * 30)
import subprocess

# Step 1: Get all saved profiles
command = ["netsh", "wlan", "show", "profiles"]
output = subprocess.check_output(command, encoding="utf-8")

profiles = []
for line in output.split("\n"):
    if "All User Profile" in line:
        profile = line.split(":")[1].strip()
        profiles.append(profile)

# Step 2: Get password for each profile
for profile in profiles:
    command = ["netsh", "wlan", "show", "profile", profile, "key=clear"]
    result = subprocess.check_output(command, encoding="utf-8")

    password = None
    for line in result.split("\n"):
        if "Key Content" in line:
            password = line.split(":")[1].strip()

    print(f"Profile: {profile}")
    if password:
        print(f"Password: {password}")
    else:
        print("Password: NOT FOUND or protected")
    print("-" * 30)
import subprocess

# Step 1: Get all saved profiles
command = ["netsh", "wlan", "show", "profiles"]
output = subprocess.check_output(command, encoding="utf-8")

profiles = []
for line in output.split("\n"):
    if "All User Profile" in line:
        profile = line.split(":")[1].strip()
        profiles.append(profile)

# Step 2: Get password for each profile
for profile in profiles:
    command = ["netsh", "wlan", "show", "profile", profile, "key=clear"]
    result = subprocess.check_output(command, encoding="utf-8")

    password = None
    for line in result.split("\n"):
        if "Key Content" in line:
            password = line.split(":")[1].strip()

    print(f"Profile: {profile}")
    if password:
        print(f"Password: {password}")
    else:
        print("Password: NOT FOUND or protected")
    print("-" * 30)
