plaintext = input("Enter plain text: ")
rails = int(input("Enter number of rails: "))

rails_list=[[] for i in range(rails)]

for i in range(rails):
    print(rails_list[i])

current=0
step=1


for char in plaintext:
    rails_list[current].append(char)
    current+=step

    if current == 0 or current == rails - 1:
        step = -step

ciphertext = "".join("".join(rail) for rail in rails_list)

print(ciphertext)
