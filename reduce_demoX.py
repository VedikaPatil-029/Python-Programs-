from functools import reduce
CheckEven= lambda NO:NO % 2 ==0 

Increment= lambda No: No + 1
 Addittion =  lambda A,B: A+B
       
def main():
        Data = [1,2,3,4,5,6]
        print("input data:", Data )

        FData = list(filter(CheckEven,Data))
        print("data after filtef:",FData)
        

        MData = list(map(Increment,FData))
        print("data after map:",MData)

        RData = reduce(Addittion,MData)
        print("data after reduce:",MData)

        

if __name__=="__main__":
    main() 