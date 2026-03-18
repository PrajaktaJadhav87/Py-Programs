# Check Armstrong Number
num = int(input())
temp = num 
total =0
digits = len(str(num))

while temp>0:
    digit = temp %10     #get last digit og no.
    total = total + digit**digits
    temp = temp // 10
if total == num :
    print(num,"is armstrong")
else:
    print(num,"is not armstrong")