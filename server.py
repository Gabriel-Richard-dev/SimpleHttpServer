import socket
import sys
from parsers import parseRequest, parseResponse


if __name__ == "__main__":
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    port  = sys.argv[1] or 2026
    s.bind(("localhost", int(port)))
    s.listen()
        
    while(True):
        conn, addr = s.accept()
        data = conn.recv(2042)
        (method, route, version) = parseRequest(data)   
        res = parseResponse(method, route, version)
        conn.sendall(res.encode('utf-8'))
        conn.close()
            