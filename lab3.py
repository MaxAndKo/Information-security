def substitution(block, n_bits):
    """S – подстановка: инверсия (побитовое NOT)"""
    mask = (1 << n_bits) - 1
    return block ^ mask


def add_key(block, key):
    """A – сложение с ключом по модулю 2 (XOR)"""
    return block ^ key


def permutation(block, n_bits):
    """P – перестановка: циклический сдвиг вправо на 1 бит"""
    lsb = block & 1
    return (block >> 1) | (lsb << (n_bits - 1))


def sp_network(x, k, n_bits, rounds=3):
    """3-раундовая SP-сеть"""
    block = x
    print(f"Исходный блок X: {block:0{n_bits}b}")
    print(f"Ключ K:          {k:0{n_bits}b}")
    print("-" * 40)

    for r in range(1, rounds + 1):
        print(f"Раунд {r}:")

        # S – подстановка (инверсия)
        block = substitution(block, n_bits)
        print(f"  После S (инверсия):        {block:0{n_bits}b}")

        # A – XOR с ключом
        block = add_key(block, k)
        print(f"  После A (XOR с ключом):    {block:0{n_bits}b}")

        # P – циклический сдвиг вправо на 1
        block = permutation(block, n_bits)
        print(f"  После P (сдвиг вправо):    {block:0{n_bits}b}")

        print()

    return block


if __name__ == "__main__":
    X = 0b11000110
    K = 0b01000011
    n_bits = 8

    Y = sp_network(X, K, n_bits, rounds=3)

    print("=" * 40)
    print(f"Зашифрованный блок Y: {Y:0{n_bits}b}")
