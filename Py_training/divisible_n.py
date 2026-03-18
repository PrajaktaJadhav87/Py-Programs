# Find Numbers Divisible by Another Number
 
start = int(input("Enter start of range: "))
end = int(input("Enter end of range: "))
divisor = int(input("Enter divisor: "))
 
print("Numbers divisible by", divisor, ":")
for i in range(start, end+1):
    if i % divisor == 0:
        print(i, end=" ")