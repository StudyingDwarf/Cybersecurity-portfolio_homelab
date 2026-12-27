with open("/var/log/auth.log", "r") as f:
    lines = f.readlines()

count = sum(1 for line in lines if "Failed password" in line)
print(f"Failed password 횟수: {count}")
