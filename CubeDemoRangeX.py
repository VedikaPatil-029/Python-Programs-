def SumCube(no):
   Sum = 0

   for i in range(1,no+1):
      Sum = Sum+ (i**3)
      return Sum

print(SumCube(50000000))

    