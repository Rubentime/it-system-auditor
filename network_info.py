import psutil
import socket
import platform
import subprocess

def collect_default_gateway():
    systeme = platform.system()
    if systeme == "Windows":
         commande = [
            "powershell", "-NoProfile", "-Command",
            "Get-NetRoute -DestinationPrefix '0.0.0.0/0' | "
            "Where-Object {$_.NextHop -ne '0.0.0.0'} | "
            "Sort-Object RouteMetric | "
            "Select-Object -First 1 -ExpandProperty NextHop"
        ]

    elif systeme == "Linux":
        commande = ["ip", "-4", "route", "show", "default"]

    elif systeme == "Darwin":
        commande = ["route", "-n", "get", "default"]
    else:
        return None
    try:
        resultat = subprocess.run(
            commande,
            capture_output=True,
            text=True,
            timeout=10,
            check=True
        )

        return resultat.stdout.strip()

    except (subprocess.SubprocessError, FileNotFoundError):
        return None

def collect_network_info():
    addr = psutil.net_if_stats()
    addrs = psutil.net_if_addrs()
    network_data = {}
    gateway = collect_default_gateway()
    for interface, addresses in addrs.items():
        ipv4 = "Non disponible"
        masque = "Non disponible"
        mac = "Non disponible"
        stats = addr[interface]
        if stats.isup:
            status = "UP"
        else:
            status = "DOWN"
        for address in addresses:
            if address.family == socket.AF_INET:
                ipv4 = address.address
                masque = address.netmask
            if address.family == psutil.AF_LINK:
                mac = address.address
        network_data[interface] = {
            "status" : status,
            "speed" : stats.speed,
            "mtu": stats.mtu,
            "ipv4": ipv4,
            "netmask" : masque,
            "mac": mac,
            "gateway": gateway
        }
    return network_data

if __name__ == "__main__":
    print(collect_network_info())