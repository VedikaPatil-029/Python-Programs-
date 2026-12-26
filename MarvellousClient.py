from MarvellousTools import*


checkEven = lambda no: (no%2==0)
Increment= lambda no: no +1


Addition= lambda a,b: a+b


    

def main():
    Data = [1,2,3,4,5,6,7,8,9,]
    print("Input Data :",Data)

    FData = list(filterX(checkEven,Data))  #do filter , check even on data
    print ("Data after filter:",FData)      #2,4,6,8

    MData = list(mapX(Increment,FData))
    print("data after map:",MData)       #3,7,9

    RData = ReduceX(Addition,MData)
    print("Data after reduce :",RData)

if __name__ == "__main__":1
main()
