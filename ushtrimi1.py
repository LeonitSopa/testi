#Shfaqja e rezultateve behet me print()

print("Hello Python\n")
print(6+10,"\n")
print(19/6,"\n")

#Variabla ne python

x = 20
emri = "Ari"
mosha = 23
gjatesia = 1.78

print("Une jom",emri,"jom",mosha,"vjeq dhe jom i gjate",gjatesia,"meter")
########################################

print(f"Une jom {emri}, jam {mosha} vjeq dhe jam i gjate {gjatesia} meter")

nr = 100
nr2 = 20
print(f"Shuma e numrit {nr} dhe numrit {nr2} eshte {nr+nr2}")
print(f"Zbritja e numrit {nr} dhe numrit {nr2} eshte {nr-nr2}")
print(f"Shumezimi e numrit {nr} dhe numrit {nr2} eshte {nr*nr2}")
print(f"Pjestimi e numrit {nr} dhe numrit {nr2} eshte {nr/nr2}")
print(f"Mbetja e numrit {nr} dhe numrit {nr2} eshte {nr%nr2}")
#################################################

emri = input("Shenoni emrin tuaj: ")
print(f"Miresevini {emri}")

shteti = input("Shenoni shtetin tuaj: ")
kryeqyteti = input("Shenoni kryeqytetin tuaj: ")
banoret = input("Shenoni banoret tuaj: ")
nacionaliteti = input("Shenoni nacionalitetin tuaj: ")
print(f"Shteti i {shteti} ka kryeqytet {kryeqyteti}, {shteti} ka {banoret} banore me nacionalitet {nacionaliteti}")