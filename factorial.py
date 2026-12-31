n=int(input("Enter a non-negative integer:"))
result=1
if n<0:
  print("Invalid number")
else:
  for i in range(1,n+1):
    result *= i
    print(result)
