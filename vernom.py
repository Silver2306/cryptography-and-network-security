al = [ 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

def encode(str, key, al):
    str = str.upper()
    key = key.upper()
    enc=""
    for i in range(len(str)):
        a = str[i]
        b = key[i]
        a = al.index(a)
        b = al.index(b)

        sum = a + b
        if sum > 26:
            x = sum%26
        else:
            x = sum    

        enc = enc + al[x]

    return enc

def decode(str, key, al):
    str = str.upper()
    key = key.upper()
    dec=""
    for i in range(len(str)):
        a = str[i]
        b = key[i]
        a = al.index(a)
        b = al.index(b)

        sum = a - b
        if sum < 0:
            x = sum%26
        else:
            x = sum    

        dec = dec + al[x]

    return dec


print("Enter a string to be encrypted")
str = input()
print("Enter a key")
key = input()
print(encode(str, key, al))
print("Enter a string to be decrypted")
str = input()
print("Enter a key")
key = input()
print(decode(str, key, al))            

