# Merge Two Dictionaries
 
dict1 = {"name": "Prajakta", "age": 19}
dict2 = {"college": "Deogiri", "branch": "ETC"}
 
# Method 1 - using update()
merged = dict1.copy()
merged.update(dict2)
 
print("Dictionary 1 =", dict1)
print("Dictionary 2 =", dict2)
print("Merged       =", merged)