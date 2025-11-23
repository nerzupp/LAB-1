n = int(input("Введите число: "))
max_num = 0
while n > 0:
    num = n % 10
    if num > max_num:
        max_num = num
    n = n // 10
print("Наибольшая цифра:", max_num)