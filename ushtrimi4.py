def city(qyteti):
    length = len(qyteti)
    print(qyteti," ka ", length, " karaktere.")
city("Prishtina")


def password(fjalekalimi):
    lengthi = len(fjalekalimi)
    if lengthi < 8:
        print("Fjalekalimi i lehte.")
    elif lengthi > 8 and lengthi < 12:
        print("Fjalekalimi i mesem.")
    else:
        print("Fjalekalimi i forte.")
    
password("23212277676")

def produkti(prod, zbritja):
    qmimi = prod - (prod * zbritja / 100)
    return (f"Produkti me qmimin {prod} me zbritje {zbritja}% eshte: {qmimi}")
print(produkti(100, 20))


def nota(mesatarja):
    lengthi = len(mesatarja)
    shuma = sum(mesatarja)
    average = shuma / lengthi
    if average >= 4.5:
        print("Suksesi juaj eshte i shkelqyer, nota mesatare eshte: ", average)
    elif average >=3.5:
        print("Suksesi juaj eshte shume i mire, nota mesatare eshte: ", average)
    elif average >=2.5:
        print("Suksesi juaj eshte i mire, nota mesatare eshte: ", average)
    else:
        print("Suksesi juaj eshte i mjaftueshem, nota mesatare eshte: ", average)

nota([4, 5, 3, 4, 5])

def lista(list):
    lengthi = len(list)
    if lengthi > 5:
        list.insert(0, 4)
        list.insert(0, 1)
    elif lengthi < 5:
        list.append(4)
        list.append(1)
    print(list)

lista([1, 2, 5, 6, ])
    