month = int(input("Введите номер месяца 1-12: "))
if month == 12 or 1 <= month <= 2:
    print("зима")
elif 3 <= month <= 5:
    print("весна")
elif 6 <= month <= 8:
    print("лето")
elif 9 <= month <= 11:
    print("осень")