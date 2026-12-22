
import socket

host = "google.com"
ip = socket.gethostbyname(host)
print(f"IP address of {host} is: {ip}")