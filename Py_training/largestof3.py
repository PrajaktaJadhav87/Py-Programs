# Find the Largest Among Three Numbers
n1 = 10
n2 = 32
n3 = 24

if n1 >= n2 and n1 >= n3:
    large = n1
elif n2 >= n1 and n2 >= n3:
    large = n2
else:
    large = n3

print(large)