def vigenere_encrypt(plaintext, key):
    plaintext = plaintext.upper().replace(" ", "")
    key = key.upper()
    encrypted = ""

    for i in range(len(plaintext)):
        p = ord(plaintext[i]) - ord('A')
        k = ord(key[i % len(key)]) - ord('A')
        encrypted += chr((p + k) % 26 + ord('A'))

    return encrypted


def vigenere_decrypt(ciphertext, key):
    ciphertext = ciphertext.upper().replace(" ", "")
    key = key.upper()
    decrypted = ""

    for i in range(len(ciphertext)):
        c = ord(ciphertext[i]) - ord('A')
        k = ord(key[i % len(key)]) - ord('A')
        decrypted += chr((c - k + 26) % 26 + ord('A'))

    return decrypted


# --- Main Program ---
plaintext = input("Enter plaintext: ")
key = input("Enter key: ")

encrypted = vigenere_encrypt(plaintext, key)
decrypted = vigenere_decrypt(encrypted, key)

print("\nEncrypted Text:", encrypted)
print("Decrypted Text:", decrypted)
