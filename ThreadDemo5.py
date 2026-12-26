
def SumEven(No):
    sum=0
    for i in range (2,No,2):
        Sum = Sum + i
    print("sum of odd element:",sum)

 
def sumodd(No):
    sum=0
    for i in range (1,No,2):
        Sum = Sum + i
    print("sum of even element:",sum)

def main():
    
    SumEven(10000000)
    sumodd(10000000)
    

    

if __name__ == "__main__":
 main()