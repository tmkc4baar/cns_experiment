import string

# Monoalphabetic substitution mapping
plain_text_alphabet = string.ascii_lowercase
cipher_alphabet = "qwertyuiopasdfghjklzxcvbnm"  # Example substitution

def encrypt(plaintext):
    plaintext = plaintext.lower()
    encrypted = ""
    for char in plaintext:
        if char in plain_text_alphabet:
            index = plain_text_alphabet.index(char)
            encrypted += cipher_alphabet[index]
        else:
            encrypted += char
    return encrypted

def decrypt(ciphertext):
    ciphertext = ciphertext.lower()
    decrypted = ""
    for char in ciphertext:
        if char in cipher_alphabet:
            index = cipher_alphabet.index(char)
            decrypted += plain_text_alphabet[index]
        else:
            decrypted += char
    return decrypted

# Example usage
message = "hello world"
cipher = encrypt(message)
plain = decrypt(cipher)

print("Original:", message)
print("Encrypted:", cipher)
print("Decrypted:", plain)
