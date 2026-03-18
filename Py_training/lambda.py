#  Display Powers of 2 Using Anonymous Function
 
n = int(input("Enter how many powers to display: "))
 
power = lambda x: 2 ** x
 
print("Powers of 2:")
for i in range(n):
    print("2 ^", i, "=", power(i))