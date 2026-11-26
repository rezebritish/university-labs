from math import*
#создаём таблицу
def tab ():
    print('+'+'-'*17+'+')
    print(f'|{"Угол,x":<7} | {"sin(x)":<7}|')
    print('-'*19)

    for x in range(0,181,15):
        rad = x*pi/180
        y = sin(rad)
        print(f'|{x:<7} | {y:<7.4f}|')
print('-'*20)
tab()

   
