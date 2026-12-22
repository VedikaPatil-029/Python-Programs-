def summation(values):
   print("values from sumassition function":,values)
def main():
       
       Data=[]

   size=int(input("enter number of elements:"))  #variable=size 
print("please enter the elements")

for i in range(size):
    no = int(input())
    Data.append(no) #in list of data append no

    summation(Data)

    print("user entered data:",Data)





if __name__ == "__main__":
    main()
