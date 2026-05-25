import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')


def reverse_string(text):
    return text[::-1]

result = reverse_string("hello")
print(result)

def reversed_string(text):
    return "".join(reversed(text))

print(reversed_string("world"))