al = [ 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', '0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
def encode(str, al, n):
    l1 = list(str)
    print(l1)
    enc=""
    for a in l1:
        pos=al.index(a)
        new=(pos+n)%len(al)
        enc = enc + al[new]
    return enc

def decode(str, al, n):
    l1 = list(str)
    print(l1)
    dec=""
    for a in l1:
        pos=al.index(a)
        new=(pos-n)%len(al)
        dec = dec + al[new]
    return dec

print("Enter position for encryption")
n=int(input())
print(n)
print("Enter a string to be encrypted")
str = input()
print(encode(str, al, n))
print("Enter a string to be decrypted")
str = input()
print(decode(str, al, n))
