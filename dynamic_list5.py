import marvellous_list
   
   

def main():
     Data = []  
     size=int(input("enter number of elements:"))  #variable=size 
     print("please enter the elements")

     for i in range(size):
      no = int(input())
     Data.append(no) #in list of data append no

     
     answer = marvellous_list.summation(Data)

     print("summation is:",answer)
    




if __name__ == "__main__":
  main()
