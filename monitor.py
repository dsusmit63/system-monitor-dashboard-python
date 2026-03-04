import psutil
import platform
from datetime import datetime


def get_system_info():
    return {
        "hostname": platform.node(),
        "os": platform.system(),
        "cpu_cores": psutil.cpu_count(),
        "boot_time": datetime.fromtimestamp(psutil.boot_time())
    }


def get_cpu_usage():
    return psutil.cpu_percent()


def get_memory():
    return psutil.virtual_memory()


def get_disk():
    return psutil.disk_usage('/')


def get_network():
    return psutil.net_io_counters()


def get_top_processes():

    processes = []

    for p in psutil.process_iter(['pid','name','cpu_percent','memory_percent']):
        processes.append(p.info)

    processes = sorted(processes, key=lambda x: x['cpu_percent'], reverse=True)

    return processes[:10]
