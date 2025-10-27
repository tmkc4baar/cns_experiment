import random
import math
from Crypto.Util.number import getPrime, inverse, bytes_to_long, long_to_bytes

class RSAEncryptor:
    def __init__(self, key_size=1024):
        self.key_size = key_size
        self.public_key = None
        self.private_key = None
        self.n = None
        
    def generate_keys(self):
        p = getPrime(self.key_size // 2)
        q = getPrime(self.key_size // 2)
        self.n = p * q
        phi = (p - 1) * (q - 1)
        e = 65537
        while math.gcd(e, phi) != 1:
            e = random.randint(2, phi - 1)
        d = inverse(e, phi)
        self.public_key = (e, self.n)
        self.private_key = (d, self.n)
        return self.public_key, self.private_key
    
    def encrypt(self, message):
        e, n = self.public_key
        message_int = bytes_to_long(message.encode('utf-8'))
        ciphertext = pow(message_int, e, n)
        return ciphertext
    
    def decrypt(self, ciphertext):
        d, n = self.private_key
        message_int = pow(ciphertext, d, n)
        message = long_to_bytes(message_int).decode('utf-8')
        return message

def main():
    key_size = 512
    rsa = RSAEncryptor(key_size)
    
    public_key, private_key = rsa.generate_keys()
    
    message = input("Enter message to encrypt: ")
    
    ciphertext = rsa.encrypt(message)
    print(f"\nOriginal message: {message}")
    print(f"Encrypted ciphertext: {ciphertext}")
    
    decrypted = rsa.decrypt(ciphertext)
    print(f"Decrypted message: {decrypted}")
    
    print(f"Success: {message == decrypted}")

if __name__ == "__main__":
    main()
