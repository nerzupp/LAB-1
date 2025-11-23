# Ввести 2 числа – высоту елки и символ. Нарисовать елочку из
# введённого символа заданной высоты. Посередине елки должен быть ствол из двух вертикальных символов "слэш".
height = int(input("Введите высоту ёлки: "))
symbol = input("Введите символ: ")
width = 2 * height
for i in range(height):
    s_symbol = i
    if i == height - 1:
        line = '||'
    else:
        line = symbol * s_symbol + '||' + symbol * s_symbol
    p = (width - len(line)) // 2
    print(' ' * p + line)
