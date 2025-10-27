import hashlib

msg = input("Enter message: ").encode('utf-8')
digest = hashlib.sha256(msg).hexdigest()
print("SHA-256:", digest)
