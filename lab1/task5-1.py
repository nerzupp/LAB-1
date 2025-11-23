# Изменить код любой предыдущей задачи - вынести циклический код в пользовательскую функцию (изменен код 4-1)
def p_num(start, end):
    if start < end:
        step = 1
    else:
        step = -1
    for i in range(start, end + step, step):
        print(i)


first_num = int(input("Введите первое число: "))
second_num = int(input("Введите второе число: "))
p_num(first_num, second_num)
