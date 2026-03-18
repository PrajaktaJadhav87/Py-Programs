string = input("Enter a string: ")
char = input("Enter a character to search: ")

for i in string:
    if i == char:
        print("YES - Character found!")
        break
else:
    print("NO - Character not found!")