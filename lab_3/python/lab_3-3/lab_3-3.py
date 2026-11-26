from functools import lru_cache
import sys

sys.setrecursionlimit(1000)


@lru_cache(None)
def fibonacci_sequence(num):
    if num == 0: return 0
    if num == 1: return 1
    return fibonacci_sequence(num-1) \
        + fibonacci_sequence(num-2)


n = int(input("Введите число: "))


if n < 0:
    print("ERROR: число введено некорректно.")
else:
    print(f'Для числа {n} число фибаначи равно {fibonacci_sequence(n)}.')
