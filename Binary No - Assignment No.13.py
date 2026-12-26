Num = int(input("Enter Number:"))
binary = ""
for i in range(Num):
    if Num > 0:
     rem = Num % 2
     binary = str(rem) + binary
     Num = Num // 2
print("Binary number is:",binary)




