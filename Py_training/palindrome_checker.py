# Complete two-pointer palindrome checker (fixed version of the snippet)
def ispalindrome(s,length):
    left = 0
    right = length - 1
    while (left<=right):
        if s[left] == s[right]:
            left += 1
            right -= 1
        else:
            return 0
    return 1
    
s = input()
length = int(input())
print(ispalindrome(s,length))