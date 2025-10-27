def generate_matrix(key):
    key = key.upper().replace("J", "I")
    matrix = []
    used = ""

    for char in key + "ABCDEFGHIKLMNOPQRSTUVWXYZ":  # J merged with I
        if char not in used:
            used += char
            matrix.append(char)

    return [list(matrix[i:i+5]) for i in range(0, 25, 5)]


def find_pos(matrix, char):
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == char:
                return i, j


def prepare_text(text):
    text = text.upper().replace("J", "I").replace(" ", "")
    prepared = ""
    i = 0
    while i < len(text):
        prepared += text[i]
        if i + 1 < len(text):
            if text[i] == text[i+1]:
                prepared += "X"
                i += 1
            else:
                prepared += text[i+1]
                i += 2
        else:
            prepared += "X"
            i += 1
    return prepared


def encrypt_pair(a, b, matrix):
    r1, c1 = find_pos(matrix, a)
    r2, c2 = find_pos(matrix, b)

    if r1 == r2:
        return matrix[r1][(c1 + 1) % 5] + matrix[r2][(c2 + 1) % 5]
    elif c1 == c2:
        return matrix[(r1 + 1) % 5][c1] + matrix[(r2 + 1) % 5][c2]
    else:
        return matrix[r1][c2] + matrix[r2][c1]


def decrypt_pair(a, b, matrix):
    r1, c1 = find_pos(matrix, a)
    r2, c2 = find_pos(matrix, b)

    if r1 == r2:
        return matrix[r1][(c1 - 1) % 5] + matrix[r2][(c2 - 1) % 5]
    elif c1 == c2:
        return matrix[(r1 - 1) % 5][c1] + matrix[(r2 - 1) % 5][c2]
    else:
        return matrix[r1][c2] + matrix[r2][c1]


def playfair_encrypt(text, key):
    matrix = generate_matrix(key)
    text = prepare_text(text)
    encrypted = ""
    for i in range(0, len(text), 2):
        encrypted += encrypt_pair(text[i], text[i+1], matrix)
    return encrypted


def playfair_decrypt(text, key):
    matrix = generate_matrix(key)
    decrypted = ""
    for i in range(0, len(text), 2):
        decrypted += decrypt_pair(text[i], text[i+1], matrix)
    return decrypted


# --- Main Program ---
key = input("Enter key: ")
plaintext = input("Enter plaintext: ")

ciphertext = playfair_encrypt(plaintext, key)
decrypted = playfair_decrypt(ciphertext, key)

print("\nPlayfair Cipher Matrix:")
matrix = generate_matrix(key)
for row in matrix:
    print(row)

print("\nEncrypted Text:", ciphertext)
print("Decrypted Text:", decrypted)
