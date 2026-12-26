def checkEven(no):
    return(no%2==0)

def Increment(no):
    return no +1


def Addition (a,b):
    return a+b

def filterX(Task,Elements):
    Result =[]
    for no in Elements:
        Ret = Task(no)
        if (Ret==True):
            Result.append(no)
    return Result


def mapX(Task,Elements):
    result =[]
    for no in Elements:
        Ret = Task(no)
        result.append(Ret)
    return result


 #[3,7,9]
def ReduceX(Task,Elements):
    Ret = 0  # creation of variable
    for no in Elements:
        Ret = Task(Ret ,no)
    return Ret

    

def main():
    Data = [1,2,3,4,5,6,7,8,9,]
    print("Input Data :",Data)

    FData = list(filterX(checkEven,Data))  #do filter , check even on data
    print ("Data after filter:",FData)      #2,4,6,8

    MData = list(mapX(Increment,FData))
    print("data after map:",MData)       #3,7,9

    RData = ReduceX(Addition,MData)
    print("Data after reduce :",RData)

if __name__ == "__main__":
    main()
