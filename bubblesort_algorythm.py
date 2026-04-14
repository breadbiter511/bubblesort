number = [10,8,45,12,71,23,63,88,24,1,9,100]
number.sort()
print(number)
number2 = [140,83,145,12,271,23,63,788,243,1,9,110,1000]
number3 = [140,83,145,12,271,23,63,788,243,1,9,110,1000]
length = len(number2)
for i in range(0,length):
    for g in range(i,length):
        if number2[i] > number2[g]:
            number2[i],number2[g] = number2[g],number2[i]
print(number2)
for i in range(0,length):
    for g in range(i,length):
        if number3[i] < number3[g]:
            number3[i],number3[g] = number3[g],number3[i]
print(number3)