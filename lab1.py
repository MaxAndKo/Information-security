def xor_binary_strings(str1: str, str2: str) -> str:
    max_len = max(len(str1), len(str2))

    num1 = int(str1, 2)
    num2 = int(str2, 2)
    result_num = num1 ^ num2

    return f"{result_num:0{max_len}b}"

def add_32bit_binary(bin_str1: str, bin_str2: str) -> str:
    if len(bin_str1) != 32 or len(bin_str2) != 32:
        raise ValueError("Обе строки должны быть длиной ровно 32 символа.")

    if not (set(bin_str1).issubset({'0', '1'}) and set(bin_str2).issubset({'0', '1'})):
        raise ValueError("Строки должны содержать только символы '0' и '1'.")

    num1 = int(bin_str1, 2)
    num2 = int(bin_str2, 2)
    total = num1 + num2

    total_32bit = total & 0xFFFFFFFF

    return f"{total_32bit:032b}"

while True:
    # 1. Вывод меню на экран
    print("\n--- ГЛАВНОЕ МЕНЮ ---")
    print("1. Сложение по модулю 2")
    print("2. Сложение по модулю 2^(32)")
    print("3. Циклический сдвиг")
    print("4. Табличные подстановки")
    print("5. Выход")

    # 2. Получение выбора от пользователя
    choice = input("\nВыберите пункт меню (1-5): ")

    # 3. Обработка выбора
    if choice == "1":
        print("Вы успешно выбрали пункт: Сложение по модулю 2")
        num1 = input("Введите 1 число: ")
        num2 = input("Введите 2 число: ")
        print("Результат сложения по модулю 2: " + xor_binary_strings(num1, num2))
    elif choice == "2":
        print("Вы успешно выбрали пункт: Сложение по модулю 2^(32)")
        num1 = input("Введите 1 число: ")
        num2 = input("Введите 2 число: ")
        print("Результат сложения по модулю 2^(32): " + add_32bit_binary(num1, num2))
    elif choice == "3":
        print("Вы успешно выбрали пункт: Циклический сдвиг")
    elif choice == "4":
        print("Вы успешно выбрали пункт: Табличные подстановки")
    elif choice == "5":
        print("Выход из программы.")
        break
    else:
        print("Ошибка! Пожалуйста, введите число от 1 до 5.")
