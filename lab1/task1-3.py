n = int(input("Введите четырёхзначное число: "))
first = n // 100
last = n % 100
result = first + last
print(result)