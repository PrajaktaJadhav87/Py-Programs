# Remove Punctuations From a String
 
import string
 
text = input("Enter a string: ")
 
result = ""
for char in text:
    if char not in string.punctuation:
        result += char
 
print("After removing punctuations:", result)