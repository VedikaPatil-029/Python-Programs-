import marvellous_list
   

def main():
     Data = []  

     size=int(input("enter number of elements:"))  #variable=size 

     print("please enter the elements")
     for i in range(size):
      no = int(input())
     Data.append(no) #in list of data append no

     
     ans=marvellous_list.summation(Data)
     print("summation is:",ans)



if __name__ == "__main__":
  main()
