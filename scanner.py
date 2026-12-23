import socket 

def check_port(host, port, timeout):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        connection = s.connect_ex((host, port))
        return connection == 0

print(check_port("localhost", 5500, 0.5))   # True if http.server is running
print(check_port("localhost", 9999, 0.5))   # False