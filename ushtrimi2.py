x = 1
while(x <= 5):
    print(x)
    x += 1

y = 10
while(y >= 1):
    print(y)
    y -= 1

z = 10
while(z <= 20):
    print(z)
    z += 2  

a = 1
while(a <= 8):
    if(a == 5):
        break
    print(a)
    a += 1

b = 5
while(b >= 0):
    if(b == 2):
        b-=1
        continue
    print(b)
    b -= 1

print("Programi vazhdon pas break dhe continue")

e = 3
while(e <= 13):
    if(e == 10):
        break
    elif(e == 5 or e == 7 or e == 9 or e == 11):
        e += 2
        continue
    print(e)
    e += 2

    
numri = int(input("Shenoni sa here deshironi te perseritet fjala Programim: "))
while(numri > 0):
    print("Programim")
    numri -= 1

for i in range(5):
    print("Numri", i)


for i in range(2,7):
    print("Numri", i)


for i in range(1,5,2):
    print("Numri", i)



for i in range (8,13):
    print("Numri", i)

shuma = 0
for i in range(1,11):
    shuma += i

print(f"Shuma e numrave 1-10 eshte {shuma}")

for i in range(20,10, -1):
    if(i % 2 == 1):
        print("Numri eshte tek:", i)

for i in range(1,4,1):
    for j in range(1,5,1):
        print(f"{i} x {j} = {i*j}")

