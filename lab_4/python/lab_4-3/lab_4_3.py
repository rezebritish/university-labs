word = input("Введите слово: ")

if not word:
    print("Ошибка ввода: строка пустая")
else:
    
    if word == word[::-1]:
        print("Это палиндром")
    else:
        print("Это не палиндром")