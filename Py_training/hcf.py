# Find HCF or GCD
 
def find_hcf(a, b):
    while b:
        a, b = b, a % b
    return a
 
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
 
hcf = find_hcf(num1, num2)
print("HCF / GCD of", num1, "and", num2, "=", hcf)