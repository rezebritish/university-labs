from random import randint

def count_even(numbers):
    count = 0
    for num in numbers:
        if num % 2 == 0:
            count += 1
    return count

n = int(input("Введите длину массива: "))

if n <= 0:
    print("ERROR")
else:
    arr = []
    for _ in range(n):
        num = randint(-100, 100)
        arr.append(num)
        print(num, end=" ")
        
    print() 
    print(f'Количество чётных элементов: {count_even(arr)}')
