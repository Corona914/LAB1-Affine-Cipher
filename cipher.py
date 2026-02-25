import random

# 1. Función para calcular el Máximo Común Divisor (GCD) [cite: 11]
def get_gcd(a, b):
    while b:
        a, b = b, a % b
    return a

# 2. Función para obtener los elementos de Z_n* [cite: 12]
def get_zn_star(n):
    return [x for x in range(1, n) if get_gcd(x, n) == 1]

# 3. Función para encontrar el inverso modular (a^-1 mod n) [cite: 13]
def get_modular_inverse(a, n):
    zn_star = get_zn_star(n)
    for b in zn_star:
        if (a * b) % n == 1:
            return b
    return None

# Definición del alfabeto: ASCII imprimible (32 a 126) [cite: 9, 14]
ALPHABET = [chr(i) for i in range(32, 127)]
N = len(ALPHABET) # n = 95

# 4a. Generación de llaves [cite: 15, 16]
def generate_key():
    zn_star = get_zn_star(N)
    a = random.choice(zn_star)
    b = random.randint(0, N - 1)
    return (a, b)

# 4b. Función para cifrar (CORREGIDA)
def encipher(filename_in, filename_out, key):
    a, b = key
    with open(filename_in, 'r', encoding='utf-8') as f_in, \
         open(filename_out, 'w', encoding='utf-8') as f_out:
        
        for line in f_in:
            ciphertext_line = ""
            for char in line:
                if char in ALPHABET:
                    x = ord(char) - 32
                    # E(x) = (ax + b) mod n
                    c = (a * x + b) % N
                    ciphertext_line += ALPHABET[c]
                else:
                    ciphertext_line += char # Mantener saltos de línea y caracteres no ASCII
            f_out.write(ciphertext_line)

# 4c. Función para descifrar (CORREGIDA)
def decipher(filename_in, filename_out, key):
    a, b = key
    a_inv = get_modular_inverse(a, N)
    print(f"Valor de a^-1 mod {N}: {a_inv}")
    
    with open(filename_in, 'r', encoding='utf-8') as f_in, \
         open(filename_out, 'w', encoding='utf-8') as f_out:
        
        for line in f_in:
            plaintext_line = ""
            for char in line:
                if char in ALPHABET:
                    c = ord(char) - 32
                    # D(c) = a^-1 * (c - b) mod n
                    x = (a_inv * (c - b)) % N
                    plaintext_line += ALPHABET[x]
                else:
                    plaintext_line += char
            f_out.write(plaintext_line)

# --- Interfaz de usuario para pruebas [cite: 27, 30] ---
if __name__ == "__main__":
    mode = input("¿Deseas (G)enerar llave, (E)ncifrar o (D)escifrar? ").upper()
    
    if mode == 'G':
        k = generate_key()
        print(f"Llave generada K = (a: {k[0]}, b: {k[1]})")
        
    elif mode == 'E':
        file_p = input("Nombre del archivo original: ")
        file_c = input("Nombre del archivo de salida: ")
        a = int(input("Valor de a: "))
        b = int(input("Valor de b: "))
        encipher(file_p, file_c, (a, b))
        print("Cifrado completado.")
        
    elif mode == 'D':
        file_c = input("Nombre del archivo cifrado: ")
        file_p = input("Nombre del archivo recuperado: ")
        a = int(input("Valor de a: "))
        b = int(input("Valor de b: "))
        decipher(file_c, file_p, (a, b))
        print("Descifrado completado.")