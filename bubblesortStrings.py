colours = ["red","green","yellow","blue","orange","pink","purple"]
colours.sort()
print(colours)
letters = ["t","f","z","r","q","o","n","x","g","h"]
letters2 = ["t","f","z","r","q","o","n","x","g","h"]
length = len(letters)
for i in range(0,length):
    for g in range(i,length):
        if letters[i] > letters[g]:
            letters[i],letters[g] = letters[g],letters[i]
print(letters)
for i in range(0,length):
    for g in range(i,length):
        if letters2[i] < letters2[g]:
            letters2[i],letters2[g] = letters2[g],letters2[i]
print(letters2)