import turtle

'''
Задание 1 
Напишите функцию, которая отображает на экран форматированный текст, 
указанный ниже: “Don't compare yourself with anyone in this world… 
if you do so, you are insulting yourself.” Bill Gates


 Задание 2
  Напишите функцию, которая принимает два числа в качестве 
  параметра и отображает все четные числа между ними.

Задание 4
 Напишите функцию, которая возвращает минимальное из пяти чисел. 
 Числа передаются в качестве параметров.
 
 Задание 3
 Напишите функцию, которая отображает заполненный квадрат из некоторого символа. 
 Функция принимает в качестве параметров: длину стороны квадрата, символ 
 
 
'''
print('Задание 3 - заполеннный квадрат')
def square(side, symbol):
    for y in range(0, side, 1):
        for z in range(0, side, 1):
            print(symbol, end='')
        print()
side = 3
symbol = '*'
square(side, symbol)



print('Задание 4 ')
def minimal(n5, n6, n7, n8, n9):
    m = min(n5, n6, n7, n8, n9)
    return m

n5 = 1
n6 = 2
n7 = 3
n8 = 4
n9 = 5
r = minimal(n5, n6, n7, n8, n9)
print(r)

print('Задание 2 ')
def odd_numbers(start1, end1):
    list1 = []
    for x in range(start1, end1+1, 1):
        if x % 2 == 0:
            #print(x, end=' ')
            list1.append(x)
    return list1

start1 = int(input('Введите start1: '))
end1 = int(input('Введите end1: '))
res = odd_numbers(start1, end1)
print(res)


print()
print()
print('Задание 1 ')
def text():
    print(f'\"Don\'t compare yourself with anyone in this world…\n'
          f'if you do so, you are insulting yourself.\"\n \t\t\t\t\t\t\t\t\t\t Bill Gates')

text()







'''
https://tproger.ru/translations/sorting-algorithms-in-python
Сортировка данных
- пузырьковая сортировка - есть готовые куски кода

'''





'''
Функции - часть программного кода, которая повторяется более 1 раза

Виды:
1- без параметров без возвращаемого значения
2- с параметрами без возвращаемого значения
3 - без параметров и с возвращаемым значением
4- с параметрами и с возвращаемым значением
'''

#1-1
def example()->None:
    n1=1
    n2=2
    n3=3
    print(f'product of numbers {n1*n2*n3}')

example()


#4
def summa3(num5, num6)->int:   #num1=num3 // num2=num4
    #print(num5 + num6)
    result = num5 + num6
    return num5 + num6

num5 = int(input('введите num5: '))
num6 = int(input('введите num6: '))
result = summa3(num5, num6) # result = return result  result = result
print(f'Сумма result: {result}')

#3
def summa2()->int:   #num1=num3 // num2=num4
    num8 = int(input('введите num1: '))
    num9 = int(input('введите num2: '))
    print(f'Сумма: {num8 + num9}')
    return num8+num9 #команда сохранения и прерывания

summa2()
# result =  return 10 --> result = 10
result = summa2() #вызов функции с сохранением результата
print(f'Переменная  result: {result}')

#2
def summa1(num1, num2):   #num1=num3 // num2=num4
    print(num1 + num2)

num1 = int(input('введите 1е число: '))
num2 = int(input('введите 2е число: '))
summa1(num1, num2) #вызов функции
summa1( int(input(' 1е число: ')), int(input(' 2е число: '))) #вызов функции
summa1(10, 20)
#в параметрах функции важно кол-во параметров и очередность
#В параметрах функции не важно название передаваемых парметров,
#если параметры называются по-разному, то это работает так:
#сначала создаются переменные в глобальной области до вызова функции,
#далее идет вызов функции в функцию передаются значения глобальных переменных
#в самой функции создаются локальные переменные с другим именем
#и туда сохраняются значения глобальных переменных
num3 = int(input('введите 3е число: '))
num4 = int(input('введите 4е число: '))
summa1(num3, num4) #num1=num3 // num2=num4

#1 - Синтаксис def название_функции(параметры):
def summa()->None:
    num1 = 10
    num2 = 20
    print(num1 + num2)


summa() #вызов функции без параметров






'''
while -while
'''
i = 0  #глобальная переменная
while i<5: #внеш цикл
    j = 0 #локальная переменная
    while j<3:  #внцтр цикл
        print(f'i = {i}, j = {j} ')
        j +=1
    print()
    i +=1
print(i)


'''
i=0 0<5? true - внутр цикл - 1<5
j=0 0<3 j=1 1<3 2<3 3<3 
'''
for i in range(0,5,1):
    for j in range(0, 3, 1):
        print(f'i = {i}, j = {j} ')
    print()


for i in range(0,5,1):
    print(f'цикл выполнится {i} раз ')

'''
икл в цикле используется для создания таблиц, также если нужно 3д  простраство

'''







