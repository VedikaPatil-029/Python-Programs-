import arithmetic
def main():
         value1 = int(input("enter 1st number:"))
         value2 = int(input("enter 2nd number:"))

         ans = arithmetic.addition(value1,value2)
         print("Addition is :", ans)

         ans = arithmetic.substraction(value1,value2)
         print("substraction is :", ans)
         

if __name__ == "__main__":
        main()