# Check Prime Number
n = int(input("Enter the no. : "))

for i in range (2,n):
    if n%i ==0:
        print(i, end=" ")
        print(n,"is not a prime no. ")
        break
else:
    print(n,"is Prime")