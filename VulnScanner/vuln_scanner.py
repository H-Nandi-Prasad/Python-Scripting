import scanner

target_ip = input('[*] Enter the IP Address : ')
ports = int(input('[*] Enter the port range : '))
vul_file = input('[*] Enter the Path to the file with Vulnerable Software : ')
print('\n')

targets = scanner.PortScan(target_ip,ports)
targets.scan()

with open(vul_file, 'r') as file:
    count = 0
    for banner in targets.banners:
        file.seek(0)
        for line in file.readlines():
            if line.strip() in banner:
                print('[!] VULNERABLE BANNER : ' + banner + ' ON PORT ' + str(targets.ports))
        count += 1