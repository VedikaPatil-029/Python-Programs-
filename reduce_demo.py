from functools import reduce
def CheckEven(NO):
       return(NO % 2 ==0 )

def Increment(No):
      return No + 1
def Addittion(A,B):
      return A+B
       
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