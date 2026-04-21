class Student:
    name = "Eriona"
    age = 20

s1 = Student()

print(s1.name)
print(s1.age)

#############################################

class Student:
    name = "Unknow"
    age = 0

s1 = Student()
s1.name = "Ardit"
s1.age = 16

print(s1.name)
print(s1.age)

#############################################

class B:
    emri = "Albi"
    mbiemri = "Sahiti"
    qyteti = "Lipjan"

b = B()
print(f"{b.emri} {b.mbiemri} jeton ne {b.qyteti}")

#############################################

class Student1:
    name = "Unknow"

    def greet(self):
        print("Hello, I am", self.name)

s1 = Student1()
s1.name = "Florian"

s1.greet()

##############################################

class Vetura:
    brand = "BMW"
    speed = 120

    def drive(self):
        print(self.brand, " eshte duke vozitur me shpejtesi ", self.speed, " km/h")
    
c1 = Vetura()
c1.drive()

###############################################

class Student2:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
s1 = Student2("Melos", 17)

print(s1.name)
print(s1.age)

s2 = Student2("Mimoza", 24)
print(f"{s2.name} eshte {s2.age} vjeqare")

################################################

class BB:
    def __init__(self, emri, mbiemri, qyteti): 
        self.emri = emri
        self.mbiemri = mbiemri
        self.qyteti = qyteti

s11 = BB("Albi", "Sahiti", "Lipjan")
print(f"{s11.emri} {s11.mbiemri} jeton ne {s11.qyteti}")

################################################

class Student3:
    def __init__(self, name):
        self.name = name
    
    def greet(self):
        print("Hello,", self.name)

s1 = Student3("Vlora")
s1.greet()

################################################

class Phone:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def show(self):
        print(self.brand, "-", self.price, "$")

p1 = Phone("iPhone 15 Pro Max", 1100)
p1.show()

p1 = Phone("Samsung", 1200)
p1.show()

################################################

class Produkti:
    def __init__(self, emri, qmimi):
        self.emri = emri
        self.qmimi = qmimi

shporta = []

def shto_produkt(emri, qmimi):
    produkti = Produkti(emri, qmimi)
    shporta.append(produkti)

def totali():
    total = 0
    for produkti in shporta:
        total += produkti.qmimi
    return total

shto_produkt("Buke", 1)
shto_produkt("Qumesht", 2)
shto_produkt("Qokollat", 3)

print("Totali i shportes eshte: ", totali(), "€")