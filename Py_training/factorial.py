# Find the Factorial of a Number
n = int(input("Enter a NO.:"))
factorial = 1
for i in range(1,n+1):
    factorial = factorial * i 
print("Factorial : ",factorial)