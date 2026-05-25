import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def is_palindrome(word):
    word = word.lower()
    return word == word[::-1]


test_word = "radar"
if is_palindrome(test_word):
    print(f"'{test_word}' - паліндром.")
else:
    print(f"'{test_word}' - не паліндром.")