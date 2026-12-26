#ios information
import psutil #ps= 
import platform

print("processor:",platform.processor())
print("Architecture:",platform.machine())
print("phisical course:",psutil.cpu_count(logical=False))
print("logicalcourse:",psutil.cpu_count(logical=True))

RAM = psutil.virtual_memory()

print("Total RAM:",RAM.total/(1024**3),"GB")

HDD = psutil.disk_usage("/")  # / is root of output
print ("Total disk size:",HDD.total/(1024**3),"GB")
print ("Used disk size:",HDD.used/(1024**3),"GB")
print ("Total free size:",HDD.free/(1024**3),"GB")

