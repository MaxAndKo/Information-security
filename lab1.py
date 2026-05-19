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

def cyclic_shift(bin_str: str, shifts_str: str, direction: str) -> str:
    # 1. Валидация и перевод количества сдвигов в число
    try:
        shifts = int(shifts_str)
    except ValueError:
        raise ValueError(f"Количество сдвигов должно быть числом, а не '{shifts_str}'")

    # 2. Если строка пустая, сдвигать нечего
    if not bin_str:
        return bin_str

    # 3. Валидация направления
    if direction not in ('<', '>'):
        raise ValueError("Направление должно быть строго '<' (влево) или '>' (вправо)")

    # 4. Оптимизация количества сдвигов (убираем лишние полные круги)
    length = len(bin_str)
    shifts = shifts % length

    # 5. Логика сдвига
    if direction == '<':
        return bin_str[shifts:] + bin_str[:shifts]
    else:
        return bin_str[length - shifts:] + bin_str[:length - shifts]

def table_substitution_from_string(bin_str: str, s_box_str: str) -> str:
    # 1. Если на вход пришла пустая строка числа, возвращаем её
    if not bin_str:
        return bin_str

    # 2. ПАРСИНГ СТРОКИ МАПЫ В СЛОВАРЬ
    s_box = {}
    if s_box_str.strip():  # Проверяем, что строка мапы не пустая
        # Разделяем пары по пробелам
        pairs = s_box_str.split()
        for pair in pairs:
            if ':' not in pair:
                raise ValueError(f"Неверный формат пары: '{pair}'. Должно быть 'ключ:значение'")

            key, value = pair.split(':', 1)
            s_box[key.strip()] = value.strip()

    # 3. ВАЛИДАЦИЯ: Число состоит только из '0' и '1'
    if not set(bin_str).issubset({'0', '1'}):
        raise ValueError("Входное число должно состоять только из '0' и '1'")

    # 4. ВАЛИДАЦИЯ СЛОВАРЯ
    if not s_box:
        raise ValueError("Словарь подстановок не может быть пустым или некорректным")

    keys_list = list(s_box.keys())
    block_len = len(keys_list[0])

    for key in keys_list:
        if len(key) != block_len:
            raise ValueError("Все ключи в мапе должны быть одинаковой длины")
        if not set(key).issubset({'0', '1'}):
            raise ValueError("Ключи в словаре должны состоять только из '0' и '1'")

    if block_len > len(bin_str):
        raise ValueError("Длина ключа не может быть больше длины входного числа")

    if len(bin_str) % block_len != 0:
        raise ValueError(f"Длина числа ({len(bin_str)}) должна быть кратна длине ключа ({block_len})")

    # 5. ОСНОВНОЙ АЛГОРИТМ ПОДСТАНОВКИ
    result_blocks = []

    for i in range(0, len(bin_str), block_len):
        block = bin_str[i : i + block_len]

        if block in s_box:
            result_blocks.append(s_box[block])
        else:
            result_blocks.append(block)

    return "".join(result_blocks)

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
        num = input("Введите число, которое будем сдвигать: ")
        count = input("Введите количество сдвигов: ")
        direction = input("Введите направление сдвига (< или >): ")
        print("Результат циклического сдвига: " + cyclic_shift(num, count, direction))
    elif choice == "4":
        print("Вы успешно выбрали пункт: Табличные подстановки")
        num1 = input("Введите число: ")
        num2 = input("Введите таблицу, где каждая пара разделена пробелом, а а ключ и значение символов \":\": ")
        print("Результат сложения по модулю 2^(32): " + table_substitution_from_string(num1, num2))
    elif choice == "5":
        print("Выход из программы.")
        break
    else:
        print("Ошибка! Пожалуйста, введите число от 1 до 5.")
