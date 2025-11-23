# Вводится четырёхзначное число (abcd). Вывести сумму ab + cd.
n = int(input("Введите четырёхзначное число: "))
first = n // 100
last = n % 100
result = first + last
print(result)
