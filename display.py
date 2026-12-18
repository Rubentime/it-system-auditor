
def display_report(system, storage, network):
    print("=" * 50)
    print("              IT SYSTEM AUDITOR")
    print("=" * 50)

    print("\n[ SYSTEM INFORMATION ]")
    print("-" * 50)

    print(f"Hostname        : {system['hostname']}")
    print(f"Operating System: {system['os_name']} {system['os_release']}")
    print(f"Architecture    : {system['architecture']}")
    print(f"Python Version  : {system['python_version']}")
    print(f"CPU Logical Cores: {system['cpu_logical_count']}")

    print("\n[ STORAGE INFORMATION ]")
    print("-" * 50)

    print(f"Drive          : {storage['path']}")
    print(f"Total          : {storage['total_bytes'] / (1024**3):.2f} GB")
    print(f"Used           : {storage['used_bytes'] / (1024**3):.2f} GB")
    print(f"Free           : {storage['free_bytes'] / (1024**3):.2f} GB")
    print(f"Usage           : {storage['usage_percent']} %")

    print("\n[ NETWORK INFORMATION ]")
    print("-" * 50)

    for interface, details in network.items():
        print(f"\nInterface       : {interface}")
        print(f"Status          : {details['status']}")
        print(f"Speed           : {details['speed']} Mbps")
        print(f"MTU             : {details['mtu']}")
        print(f"IPv4            : {details['ipv4']}")
        print(f"Netmask         : {details['netmask']}")
        print(f"MAC Address     : {details['mac']}")
        print(f"Gateway         : {details['gateway']}")
        print("-" * 50)