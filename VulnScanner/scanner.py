import socket
from IPy import IP


class PortScan():

    banners = []
    ports = []

    def __init__(self,target,port):
        self.target = target
        self.port = port

    def scan(self):
        for port in range(1, 500):
            self.scan_port(port)

    def check_ip(self):
        try:
            IP(self.target)
            # this produces the type <class 'IPy.IP'> which is not acceptable for the socket.connect() , the string type is acceptable.
            return str(self.target)
        except ValueError :
            return socket.gethostbyname(self.target)

    def scan_port(self,port):
        try:
            converted_ip = self.check_ip()
            sock = socket.socket()
            sock.settimeout(0.5)
            sock.connect((converted_ip,self.port))
            self.ports.append(port)
            try:
                banner = sock.recv(1024).decode().strip('\n').strip('\r')
                self.banners.append(banner)
            except:
                self.banners.append(' ')
            socket.close()
        except:
           pass





