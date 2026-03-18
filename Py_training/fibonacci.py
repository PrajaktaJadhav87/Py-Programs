# Print the Fibonacci Sequence
i = 1
N = int(input("No. :"))

first_term =0
sec_term =1
print(first_term)
print(sec_term)

while i <= N:
    Third_term =first_term + sec_term
    print(Third_term)
    first_term = sec_term      
    sec_term = Third_term
    i = i+1