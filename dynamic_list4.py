def sumassition(values):
   
   sum = 0
   for x in values:
          sum=sum+x
          print("summation is:",sum)
   
   
def main():
     Data = []  
     size=int(input("enter number of elements:"))  #variable=size 
     print("please enter the elements")

for i in range(size):
    no = int(input())
  Data.append(no) #in list of data append no
summation(Data)

    




if __name__ == "__main__":
       main()
