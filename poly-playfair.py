# Minimal Playfair Cipher (Encryption only)

k = input("Enter key: ").upper().replace('J','I')
t = input("Enter text: ").upper().replace('J','I').replace(' ','')
m = ''.join(dict.fromkeys(k + 'ABCDEFGHIKLMNOPQRSTUVWXYZ'))
M = [list(m[i:i+5]) for i in range(0,25,5)]

def pos(c):
    for i in range(5):
        if c in M[i]: return i, M[i].index(c)

# prepare text pairs
p = ''
i = 0
while i < len(t):
    a = t[i]
    b = t[i+1] if i+1 < len(t) else 'X'
    if a == b: p += a+'X'; i += 1
    else: p += a+b; i += 2
if len(p)%2: p += 'X'

# encrypt
e = ''
for i in range(0,len(p),2):
    a,b=p[i],p[i+1]
    ra,ca=pos(a); rb,cb=pos(b)
    if ra==rb: e+=M[ra][(ca+1)%5]+M[rb][(cb+1)%5]
    elif ca==cb: e+=M[(ra+1)%5][ca]+M[(rb+1)%5][cb]
    else: e+=M[ra][cb]+M[rb][ca]

print("Encrypted:", e)