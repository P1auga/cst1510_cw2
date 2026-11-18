import re

log_data = 'User 192.168.1.1 logged in. Failed login from 10.0.0.55. Connection closed by 192.168.1.1.'

pattern = r"\b(?:\d{1,3}\.){3}\d{1,3}\b"
ips = re.findall(pattern, log_data)

unique = set(ips)
print("IPs found:", ips)
print("Unique IP count:", len(unique))
