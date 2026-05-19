def xor(a, b):
    return ''.join(str(int(x) ^ int(y)) for x, y in zip(a, b))


def invert_bits(s):
    return ''.join('1' if c == '0' else '0' for c in s)


def cyclic_shift_left(s, n=1):
    n = n % len(s)
    return s[n:] + s[:n]


def round_function_F(R, K):
    step_a = xor(R, K)
    step_s = invert_bits(step_a)
    step_p = cyclic_shift_left(step_s, 1)
    return step_p


def feistel_network(X, K, rounds=3):
    half = len(X) // 2
    L = X[:half]
    R = X[half:]

    print(f"Входной блок = {X}")
    print(f"L0 = {L}, R0 = {R}")
    print(f"Ключ K = {K}")
    print(f"Количество раундов: {rounds}\n")

    for i in range(1, rounds + 1):
        F_result = round_function_F(R, K)
        new_R = xor(L, F_result)
        # Обмен местами в каждом раунде
        L = R
        R = new_R

        print(f"--- Раунд {i} ---")
        print(f"  F(R{i-1}, K) = {F_result}")
        print(f"  L{i} = R{i-1} = {L}")
        print(f"  R{i} = L{i-1} XOR F = {R}")

    # В последнем раунде согласно сети Фейстеля блоки не меняются местами
    # (компенсируется перестановкой при записи результата)
    Y = R + L
    print(f"\n  Результат (с учётом того, что в последнем раунде")
    print(f"  блоки не меняются местами): Y = {Y}")
    return Y


if __name__ == "__main__":
    X = "1100110111011001"
    K = "01000011"
    rounds = 3

    print("АЛГОРИТМ ФЕЙСТЕЛЯ — ШИФРОВАНИЕ")
    Y = feistel_network(X, K, rounds)
