
import psutil
def get_cpu_usage():
	cpu_usage = psutil.cpu_percent(interval=1)
	return cpu_usage
def get_memory_usage():
	memory=psutil.virtual_memory()
	return{
		"total":round(memory.total/(1024**3),2),
		"used" : round(memory.used/(1024**3),2),
		"available" : round(memory.available/(1024**3),2),
		"percent" : memory.percent
	}
def get_disk_usage():
	disk=psutil.disk_usage("/")
	return {
		"total":round(disk.total/(1024**3),2),
		"used":round(disk.used/(1024**3),2),
		"free":round(disk.free/(1024**3),2),
		"percent" : disk.percent
	}
def get_system_health():
    return {
        "cpu": get_cpu_usage(),
        "memory": get_memory_usage(),
        "disk": get_disk_usage()
    }
