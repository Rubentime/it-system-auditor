from datetime import datetime
import os
import platform
import socket

def collect_system_info():
    return {
                "captured_at" : datetime.now().astimezone().isoformat(),
                "hostname" : socket.gethostname(),
                "os_name" : platform.system(),
                "os_release" : platform.release(),
                "architecture" : platform.machine(),
                "python_version" : platform.python_version(),
                "cpu_logical_count" : os.cpu_count()
            }
