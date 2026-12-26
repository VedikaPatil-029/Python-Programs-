import multiprocessing
import time
import os

def SumCube(No):
   Sum = 0
   print("PID is:",os.getpidgetpid())
   for i in range(1,No+1):
      Sum = Sum + (i**3)
      return Sum
   
def main():
   print("PID of main process is:",os.getpidgetpid())

   for i in range(1,No+1):
    start_time =time.perf_counter()
   Data= [10000000,20000000,30000000,40000000]
   Result =[]

   pobj=multiprocessing.Pool()  # all methods are in pool
   Result= pobj.map(SumCube,Data)

   pobj.close()
   pobj.join()  # wait for execute another process

  
   end_time=time.perf_counter()
   print(Result)
   print(f"Time required {end_time-start_time:.4f}")

if __name__=="__main__":
   main()

    