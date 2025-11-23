group_number = input("Введите номер группы: ")
filename = f"{group_number}.txt"
with open(filename, 'w', encoding='utf-8') as f2:
    print("\nВведите данные студентов")
    while True:
        surname = input("\nФамилия: ")
        if not surname:
            break
        email = input("Email: ")
        f2.write(f"{surname} {email}\n")
with open(filename, 'r', encoding='utf-8') as f2:
    print(f"\nСписок студентов группы {group_number}:")
    for line in f2:
        line = line.replace("\n", "")
        print(line)