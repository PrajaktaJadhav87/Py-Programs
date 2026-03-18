# Access Index of a List Using for Loop
 
my_list = ["apple", "banana", "mango", "orange", "grapes"]
 
print("Using range and len:")
for i in range(len(my_list)):
    print("Index", i, "=", my_list[i])
 
print("\nUsing enumerate:")
for index, value in enumerate(my_list):
    print("Index", index, "=", value)