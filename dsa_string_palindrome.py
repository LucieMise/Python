'Palindrome Patterns'

'Easy'
'''
Find if a string or substring is a palindrome.
Palindrome is a string that reads the same forwards and backwards.
'''
'Remember to consider case sensitivity and alphanumeric characters.'

def is_palindrome(s: str) -> bool:
    return s == s[::-1]
print(is_palindrome("racecar"))  # True
print(is_palindrome("hello"))    # False


'Medium'
