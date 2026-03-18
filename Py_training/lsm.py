#  Find LCM
 
def find_hcf(a, b):
    while b:
        a, b = b, a % b
    return a

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
 
hcf = find_hcf(num1, num2)
lcm = (num1 * num2) // hcf
print("LCM of", num1, "and", num2, "=", lcm)