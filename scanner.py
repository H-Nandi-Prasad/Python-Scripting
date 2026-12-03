import socket
from IPy import IP

def scan_ip(ip_add):
    IPAdd = check_ip(ip_add)

    print("Scanning : " + str(IPAdd))

    print('[*] scanning the ports.....')

    for port in range(1, 85):
        scan_port(port, IPAdd)

def check_ip(IPAddress):
    try:
        converted_ip = IP(IPAddress)
        # this produces the type <class 'IPy.IP'> which is not acceptable for the socket.connect() , the string type is acceptable.
        return str(converted_ip)
    except ValueError :
        converted_ip = socket.gethostbyname(IPAddress)
        return converted_ip

def get_banner(s):
    return s.recv(1024)

def scan_port(port,IPAddress):
    try:
        sock = socket.socket()
        sock.settimeout(0.5)
        sock.connect((IPAddress,port))
        try:
            banner = get_banner(sock)
            print('[+] port '+ str(port) +' is open -> ' + str(banner.decode().strip('\n')))
        except:
            print('[+] port ' + str(port) + ' is open' )
    except:
       pass

if __name__ == "__main__":
    targets = input('Enter the IP to scan : ')

    if ',' in targets:
        for ip_add in targets.split(','):
            scan_ip(ip_add.strip())
    else:
        scan_ip(targets)



