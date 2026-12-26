import time
def SumEven(No):
    Sum=0
    for i in range (2,No,2):
        Sum = Sum + i
    print("sum of odd element:",Sumum)

 
def SumOdd(No):
    Sumum=0
    for i in range (1,No,2):
        Sum = Sum + i
    print("sum of odd element:",sum)

def main():
    start_time=time.perf_counter()
    
    SumEven(10000000)
    SumOdd(10000000)
    
    end_time=time.perf_counter()
    print(f"Time required :{end_time-start_time:.4f}")  # f for foramting print # .4 means after decimal point only get 4 numbers
    

if __name__ == "__main__":
     main()