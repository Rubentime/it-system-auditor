import shutil 
from pathlib import Path


def collect_storage_info():

    path_actuel = Path.cwd().parents[-1]
    disk_storage= shutil.disk_usage(path_actuel)
    total = disk_storage.total 
    used = disk_storage.used 
    free = disk_storage.free 

    usage_percent = round((used * 100) / total, 3)

    return {
        "path": str(path_actuel),
        "total_bytes": total,
        "used_bytes": used,
        "free_bytes": free,
        "usage_percent": usage_percent
    }

if __name__ == "__main__":
    print(collect_storage_info())