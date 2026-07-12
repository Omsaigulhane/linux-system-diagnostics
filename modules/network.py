import subprocess
import socket 
import psutil 
def check_ping(host="8.8.8.8"):
	result = subprocess.run(
		["ping","-c","4", host],
		capture_output=True,
		text = True
	)
	return result.returncode == 0
def check_dns(domain="google.com"):
	try:
		socket.gethostbyname(domain)
		return True
	except socket.gaierror:
		return False

def get_default_gateway():
	result = subprocess.run(["ip","route"],capture_output=True,text=True)
	for line in result.stdout.splitlines():
		if line.startswith("default"):
			return line.split()[2]
	return None 
def get_network_interfaces():
	interfaces = {}
	stats = psutil.net_if_stats()
	for name,stat in stats.items():
		interfaces[name] = {
		 "is_up": stat.isup,
                "speed": stat.speed
        }
	return interfaces 
def get_open_ports():
	ports = []
	for conn in psutil.net_connections(kind="inet"):
		if conn.status=="LISTEN":
			ports.append(conn.laddr.port)
	return sorted(set(ports))
def get_network_health():
    return {
        "internet": check_ping(),
        "dns": check_dns(),
        "gateway": get_default_gateway(),
        "interfaces": get_network_interfaces(),
        "ports": get_open_ports()
    }
