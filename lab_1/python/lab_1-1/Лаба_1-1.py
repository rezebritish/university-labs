def tab (name, age, ball):
    print(('+'+'-'*12)*3+'+')
    print(f'|{"Имя":<12}|{"Возраст":<12}|{"Средний балл":<12}')
    print(('+'+'-'*12)*3+'+')
    print(f'|{name:<12}|{age:<12}|{ball:<12.2f}')
    print(('+'+'-'*12)*3+'+')
    None

#Вводим данные
print("Введите cвоё имя:")
name = str(input())

print("Введите свой возраст:")
age = int(input())

print("Введите ваш средний балл:")
ball = float(input())

#вызывем tab
tab (name, age, ball)