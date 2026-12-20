a = int(input("Enter first number:"))
b = int(input("Enter second number:"))
x = input("enter the key")

if x == '+':
   print(a + b)

elif x == '-':
   print( a - b)

elif x == '*':
   print(a * b)

elif x == '/':
     print( a / b)

elif x == '%':
     print( a % b)

else:
    print("no match found")