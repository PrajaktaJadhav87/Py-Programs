no = list(map(int,input().split()))    # fundamental concepts 
max =no[0]
for i in no:
    if i>max:
        max=i
print(max)