num1 = int(input("Enter number 1: "))
num2 = int(input("Enter number 2:"))
max = lambda num1,num2: num1 if num1 < num2 else num2
print(max(num1,num2))