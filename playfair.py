str = ""
key = input("Enter key: ")

for ch in key + 'abcdefghijklmnopqrstuvwxyz':
    if ch not in str and ch != 'j':
        str = str+ch

matrix=[]
for i in range(0,25,5):
    matrix.append(list(str[i:i+5]))

for row in matrix:
    print(row)

pt= input("Enter plain text: ")
text = pt.replace(" ","").lower()
 
def make_pairs(str):
    i = 0
    pairs = []
    while i <len(text):
        first = text[i]
        if i+1 == len(text):
            pairs.append(first + "x")
            i = i+1
        elif first == text[i+1]:
            pairs.append(first + "x")
            i = i+1
        else:
            pairs.append(first + text[i+1])
            i = i+2
    return pairs
print(make_pairs(str))
