# pip install pycryptodome
from Crypto.Cipher import DES

def pad(b):
    n = 8 - (len(b) % 8)
    return b + bytes([n]) * n

def unpad(b):
    return b[:-b[-1]]

key = b"8bytekey"              
plain = b"hello world"

cipher = DES.new(key, DES.MODE_ECB)
ct = cipher.encrypt(pad(plain))
print("cipher (hex):", ct.hex())