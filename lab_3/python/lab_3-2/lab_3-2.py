import sys
from functools import lru_cache

sys.setrecursionlimit(1000)

@lru_cache(maxsize=None)
def factorial(num):
    if num == 0 or num == 1: return 1 
    return num * factorial(num-1)


n = int(input("Введите число: "))

if n<0:
    print ("ERROR: введено неверное число.")
elif n>=1000:
    print ("ERROR: число слишком большое, программа может не работать из-за лимита рекурсии.")
else:
    print(f'Факториал числа {n} равен {factorial(n)}.')