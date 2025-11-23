def binary(x):
    return bin(x)[2:]
n = int(input("Введите десятичное число: "))
b = binary(n)
print(f"Десятичное число {n} в двоичном представлении: {b}")