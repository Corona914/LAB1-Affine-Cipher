import random

def get_gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def get_zns(n):
    return [x for x in range(1, n) if get_gcd(x, n) == 1]


def get_inv(a, n):
    zn_star = get_zns(n)
    for b in zn_star:
        if (a * b) % n == 1:
            return b
    return None


ALPHA = [chr(i) for i in range(32, 127)]
N = len(ALPHA)


def gen_key():
    zn_star = get_zns(N)
    a = random.choice(zn_star)
    b = random.randint(0, N - 1)
    return (a, b)


def encipher(filename_in, filename_out, key):
    a, b = key
    with open(filename_in, 'r', encoding='utf-8') as f_in, \
         open(filename_out, 'w', encoding='utf-8') as f_out:

        for line in f_in:
            ciphertext_line = ""
            for char in line:
                if char in ALPHA:
                    x = ord(char) - 32
                    c = (a * x + b) % N
                    ciphertext_line += ALPHA[c]
                else:
                    ciphertext_line += char

            f_out.write(ciphertext_line)


def decipher(filename_in, filename_out, key):
    a, b = key
    a_inv = get_inv(a, N)
    print(f"Valor de a^-1 mod {N}: {a_inv}")

    with open(filename_in, 'r', encoding='utf-8') as f_in, \
         open(filename_out, 'w', encoding='utf-8') as f_out:

        for line in f_in:
            ciphertext_line = ""
            for char in line:
                if char in ALPHA:
                    x = ord(char) - 32
                    p = (a_inv * (x - b)) % N
                    ciphertext_line += ALPHA[p]
                else:
                    ciphertext_line += char

            f_out.write(ciphertext_line)


if __name__ == "__main__":
    mode = input("(G)enerar llaves, (E)ncifrar, (D)ecifrar: ").upper()

    if mode == 'G':
        k = gen_key()
        print(f"Llaves K = (a: {k[0]}, b: {k[1]})")

    elif mode == 'E':
        file_p = input("Nombre del archivo original: ")
        file_c = input("Nombre del archivo de salida: ")
        a = int(input("Valor de a: "))
        b = int(input("Valor de b: "))
        encipher(file_p, file_c, (a, b))
        print("Texto Cifrado")

    elif mode == 'D':
        file_p = input("Nombre del archivo cifrado: ")
        file_c = input("Nombre del archivo recuperado: ")
        a = int(input("Valor de a: "))
        b = int(input("Valor de b: "))
        decipher(file_p, file_c, (a, b))
        print("Texto Descifrado")

    