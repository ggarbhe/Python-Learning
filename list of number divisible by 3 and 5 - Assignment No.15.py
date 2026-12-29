num = [1,2,30,45,5,6,15]
divisible_num = list(filter(lambda x : x%3==0 and x%5==0,num))
print(divisible_num)