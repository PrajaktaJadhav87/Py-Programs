# Count the Number of Each Vowel
 
sentence = input("Enter a string: ")
 
vowels = "aeiouAEIOU"
count = {"a": 0, "e": 0, "i": 0, "o": 0, "u": 0}
 
for char in sentence:
    if char in vowels:
        count[char.lower()] += 1
 
print("\nVowel counts:")
for vowel, num in count.items():
    print(vowel, "=", num)