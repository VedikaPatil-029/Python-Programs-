def main():
   Data=[]  #list of data 

   size=int(input("enter number of elements:"))  #variable=size 
   print("please enter the elements")

   for i in range(size):
    no = int(input())
    Data.append(no) #in list of data append no

    sum = 0
    for x in Data:
       sum=sum+x
    print("summation is:",sum)






if __name__ == "__main__":
    main()
