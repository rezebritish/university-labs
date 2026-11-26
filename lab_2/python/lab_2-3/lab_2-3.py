 from random import*

a = [[0]*5 for _ in range (5)]
b = [[0]*5 for _ in range (5)]

print("Начальная матрица:", '\n')
for i in range(5):
    for j in range(5):
        a[i][j] = randint(-100, 100)
        print(a[i][j], end=" ")

    print('\n')

print('\n')
print("Транспонированная матрица:", '\n')
for i in range(5):
    for j in range(5):
        b[i][j] = a[j][i]
        print(b[i][j], end=" ")
    print('\n')