import socket

target = input("Enter target (IP or domain): ")

# Resolve domain to IP
try:
    target_ip = socket.gethostbyname(target)
except:
    print("Invalid target")
    exit()

print(f"\nScanning target: {target_ip}")
print("-" * 40)

# Common ports to scan
ports = [21, 22, 23, 25, 53, 80, 110, 139, 143, 443, 445, 8080]

for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket.setdefaulttimeout(1)

    result = s.connect_ex((target_ip, port))

    if result == 0:
        print(f"[+] Port {port} is OPEN")
    s.close()