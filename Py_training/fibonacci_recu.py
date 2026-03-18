# Display Fibonacci Sequence Using Recursion
 
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)
 
n = int(input("How many terms? "))
 
print("Fibonacci Sequence:")
for i in range(n):
    print(fibonacci(i), end=" ")