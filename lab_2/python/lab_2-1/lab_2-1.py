from random import*
import sys

n = int(input("Введите рамер массива: " ))

if n <= 0:
    print("Размер массива должен быть больше нуля")
    sys.exit()

a = [0]*n
k = 0
summ = 0

for i in range(n):
    a[i] = randint(-100,100)
    print(a[i])

    if a[i] > 0:
        k += 1
        summ += a[i]

if k > 0:
    print(f"Среднее значение положительных чисел: {summ / k:.2f}")
else:
    print("В массиве нет положительных чисел")

