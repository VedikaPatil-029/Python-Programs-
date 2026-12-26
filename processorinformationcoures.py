#ios information
import psutil #ps= 
import platform

print("processor:",platform.processor())
print("Architecture:",platform.machine())
print("phisical course:",psutil.cpu_count(logical=False))
print("logicalcourse:",psutil.cpu_count(logical=True))