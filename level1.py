import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')


#1 метод
def find_minimum(a, b, c):
    result = min(a, b, c)
    print(f"Найменше число: {result}")

find_minimum(10, 5, 15)

#2 метод
def find_minimum_by_comparing(a, b, c):
    if a <= b and a <= c:
        minimum = a
    elif b <= a and b <= c:
        minimum = b
    else:
        minimum = c
    
    print(f"Найменше число: {minimum}")

find_minimum_by_comparing(7, 3, 9) 