from random import*

a = [[0] * 5 for _ in range(5)]
mn = 0
Mini = 0
Minj = 0

for i in range (5):
    for j in range (5):
        a[i][j] = randint(-100, 100)
        print(a[i][j], end=" ")

        if i == 0 and j == 0:
            mn = a[i][j]
            iMin = i
            jMin = j

        elif a[i][j] < mn:
            mn = a[i][j]
            iMin = i
            jMin = j
    print('\n')

print("Минимальный элемент:", mn)
print("Строка:", iMin + 1)
print("Столбец:", jMin + 1)