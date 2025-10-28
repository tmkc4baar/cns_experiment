# Monoalphabetic Substitution Cipher

alpha = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
key = "QWERTYUIOPASDFGHJKLZXCVBNM"   # fixed substitution key

msg = input("Enter message: ").upper()
enc = ""

for ch in msg:
    if ch in alpha:
        enc += key[alpha.index(ch)]
    else:
        enc += ch

print("Encrypted:", enc)

# decrypt back
dec = ""
for ch in enc:
    if ch in key:
        dec += alpha[key.index(ch)]
    else:
        dec += ch
print("Decrypted:", dec)