# Find Armstrong Number in an Interval
# above as it is but in intervel:   # Q. 20
start = int(input())
end = int(input())

for num in range(start,end+1):
    temp=num
    total =0
    digits =len(str(num))

    while temp>0:
        digit = temp %10     #get last digit og no.
        total = total + digit**digits
        temp = temp // 10

    if total == num:
        print(num,end=" ")