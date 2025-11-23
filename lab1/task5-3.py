# Напишите 3 функции расчета площадей прямоугольника, круга и
# треугольника. Спросите у пользователя, площадь какой фигуры ему нужно
# рассчитать, спросите необходимые исходные данные и выведите результат
# расчета.
import math


def pr():
    a = float(input("Длина: "))
    b = float(input("Ширина: "))
    return a * b


def circle():
    r = float(input("Радиус: "))
    return math.pi * r ** 2


def tr():
    a = float(input("Основание: "))
    h = float(input("Высота: "))
    return 0.5 * a * h


print("Выберите номер фигуры:")
print("1 - прямоугольник")
print("2 - круг")
print("3 - треугольник")
choice = input("Введите её номер(1/2/3): ")
if choice == '1':
    result = pr()
    print("Площадь прямоугольника:", result)
elif choice == '2':
    result = circle()
    print("Площадь круга:", result)
elif choice == '3':
    result = tr()
    print("Площадь треугольника:", result)
