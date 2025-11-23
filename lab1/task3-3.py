import random
secret_number = random.randint(1, 10)
attempts = 3
print("Угадайте число от 1 до 10")
while attempts > 0:
    g = int(input("Введите число: "))
    if g == secret_number:
        print("Вы угадали")
        break
    elif g < secret_number:
        print("Введенное число меньше, чем загаданное")
    else:
        print("Введенное число больше, чем загаданное")
    attempts -= 1
if attempts == 0:
    print("Вы проиграли. Загаднное число:", secret_number)