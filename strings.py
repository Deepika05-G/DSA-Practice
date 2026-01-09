# String problems - DSA Practice

# 1. Reverse a string
def reverse_string(s):
    return s[::-1]

# 2. Check palindrome
def is_palindrome(s):
    return s == s[::-1]

# 3. Count vowels in string
def count_vowels(s):
    vowels = "aeiouAEIOU"
    count = 0
    for char in s:
        if char in vowels:
            count += 1
    return count

# 4. Remove spaces from string
def remove_spaces(s):
    return s.replace(" ", "")

# 5. Find length of string without len()
def string_length(s):
    count = 0
    for _ in s:
        count += 1
    return count
