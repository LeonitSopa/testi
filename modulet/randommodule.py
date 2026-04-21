import random

# print(random.randint(1, 10))
# print(random.random())
# print(random.choice([2,6,1,14,17]))
# print(random.uniform(5,9))

# lista = [90, 60, 30, 10]
# random.shuffle(lista)

# print(lista)


# numri = random.randint(1,10)
# guess = int(input("Gjeje numrin (1-10): "))

# if guess == numri:
#     print("Bravo! E gjete sakte")
# else:
#     print("Gabim! Numri ishte:", numri)


# nxenesit = ["Ardi", "Bora", "Luan", "Sara", "Dion"]
# ekipi = random.sample(nxenesit, 2)
# print("Ekipi i zgjedhur eshte: ", ekipi)


# zari = random.randint(1, 6)
# print("Rezultati i zarit eshte:", zari)

# if zari == 6:
#     print("Fitove bonus!")


# numri = random.randint(1, 10)

# tentativa = 3

# while tentativa > 0:
#     guess = int(input("Gjeje numrin (1-10):"))

#     if guess == numri:
#         print("Bravo! E gjete sakte", numri)
#         break

#     elif guess < numri:
#         print("Numri eshte me i madh")
        
#     else:
#         print("Numri eshte me i vogel")
    
#     tentativa -= 1
#     print("Tentativa te mbetura:", tentativa)

# if tentativa == 0:
#     print("Loja mbaroi! Numri ishte:", numri)


# opsionet = ["Gure", "Leter", "Gersher"]
# options = random.choice(opsionet)
# opsionet2 = input("Zgjedhni njeren (Gure, Leter, Gersher)")
# if options == "Gure":
#     if opsionet2 == "Leter":
#         print("Fitove")
#         print(options)
#     elif opsionet2 == "Gersher":
#         print("Humbe")
#         print(options)
#     elif opsionet2 == "Gure":
#         print("Barazim")
#         print(options)

# elif options == "Leter":
#     if opsionet2 == "Leter":
#         print("Barazim")
#         print(options)
#     elif opsionet2 == "Gersher":
#         print("Fitove")
#         print(options)
#     elif opsionet2 == "Gure":
#         print("Humbe")
#         print(options)
    
# elif options == "Gersher":
#     if opsionet2 == "Leter":
#         print("Humbe")
#         print(options)
#     elif opsionet2 == "Gersher":
#         print("Barazim")
#         print(options)
#     elif opsionet2 == "Gure":
#         print("Fitove")
#         print(options)

# else:
#     print("Inputi gabim")




import math

# numri = random.randint(1,10)
# numri2 = random.randint(1,10)
# print(round(math.pow(numri, 2) + math.sqrt(numri2), 2))

# n1 = float(input("Shenoni numrin e pare: "))
# n2 = float(input("Shenoni numrin e dyte: "))
# n3 = float(input("Shenoni numrin e trete: "))
# n4 = float(input("Shenoni numrin e katert: "))

# n11 = round(n1,2)
# n22 = round(n2,2)
# n33 = round(n3,2)
# n44 = round(n4,2)

# lista = []
# lista.append([n11,n22,n33,n44])
# print(lista)

numrii = random.randint(1,20)
if numrii < 10:
    print(f"Numri {numrii} eshte numer njeshifror")
else:
    print(f"Numri {numrii} eshte umer dyshifror")