import hashlib

# Take input from user
msg = input("Enter message: ").encode('utf-8')

# Compute SHA-512 hash
digest = hashlib.sha512(msg).hexdigest()

# Print the hash
print("SHA-512:", digest)
