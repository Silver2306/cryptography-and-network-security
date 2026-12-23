key = input("Enter key: ")
plaintext = input("Enter plaintext: ")
matrix = []

def encrypt(plaintext, key):
    col = len(key)
    row = len(plaintext) / col
    size = int(col*row)
    matrix.append(list(key))

    while ((len(plaintext)%col) != 0):
        plaintext+= "x"
        
    for i in range(0, size, col):
        matrix.append(list(plaintext[i:i+col]))

    for row in matrix:
        print(row)

    cipher = ""
    sorted_key = sorted(key)

    for char in sorted_key:
        curr = key.index(char)

        for r in range(1, col):
            cipher += matrix[r][curr]

    return cipher

dec_matrix = []
def decrypt(ciphertext, key):
    col = len(key)
    sorted_key = sorted(key)
    row = int(len(ciphertext) / col)
    size = int(col*row)

    for r in range(row):
        empty_row = []
        for c in range(col):
            empty_row.append("")
        dec_matrix.append(empty_row)

    cipher_index = 0
    for char in sorted_key:
        curr_col = key.index(char)
        for r in range(row):
            dec_matrix[r][curr_col] = ciphertext[cipher_index]
            cipher_index+=1

    for r in dec_matrix:
        print(r)

    plain = ""
    for r in range(row):
        for c in range(col):
            plain += dec_matrix[r][c]

    return plain.rstrip("x")
            
plaintext = "".join(plaintext.split())
cipher = encrypt(plaintext, key)
print(cipher)
plain = decrypt(cipher, key)
print(plain)
