def checkEven(no):
    return(no%2==0)

def Increment(no):
    return no +1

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

def main():
    Data = [1,2,3,4,5,6]
    print("Input Data :",Data)

    FData = list(filterX(checkEven,Data))  #do filter , check even on data
    print ("Data after filter:",FData)

    MData = list(mapX(Increment,FData))
    print("data after map:",MData)

if __name__ == "__main__":
    main()
