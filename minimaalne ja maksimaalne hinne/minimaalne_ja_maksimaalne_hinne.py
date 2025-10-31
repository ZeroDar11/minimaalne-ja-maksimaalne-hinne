hinded = [1, 2, 3, 4, 5]


minmaalne_hinne = hinded[0]
maximum_hinne = hinded[0]


for hinne in hinded:
    if hinne < minmaalne_hinne:
        minmaalne_hinne = hinne
    if hinne > maximum_hinne:
        maximum_hinne = hinne

print("Minimaalne hinne:", minmaalne_hinne)
print("Maksimaalne hinne:", maximum_hinne)
