def ascii_decrypt(str):
    l1 = list(str)
    print(l1)
    dec=""
    for a in l1:
        pos = ord(a)
        new = 32+(pos - 3 - 32)% 95
        dec=dec+chr(new)
    return dec

print("Enter a string to be decrypted")
str = input()
print(ascii_decrypt(str))
