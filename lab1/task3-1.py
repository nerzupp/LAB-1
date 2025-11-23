total = 0
n = True
while n:
    num = int(input("Введите число: "))
    if num == -1:
        n = False
    else:
        total += num
print("Сумма введенных чисел:", total)