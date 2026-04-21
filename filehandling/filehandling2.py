with open("students.txt", "w+") as file:
    file.write("Ardit\n")
    file.write("Sara\n")
    file.write("Luan\n")

    file.seek(0)
    print("Lista e studenteve: ")
    print(file.read())

##########################################

print(" Krijo listen e klases ")

with open("klasa.txt", "w+") as file:
    for i in range(3):
        emri = input(f"Shkruaj emrin e nxenesit {i+1}: ")
        file.write(emri + "\n")

    file.seek(0)
    print("\nLista e re e nxenesve:")
    print(file.read())

#########################################

name = input("Shkruaj emrin e studentit: ")

with open("students.txt", "a+") as file:
    file.write(name + "\n")

    file.seek(0)
    print("\nTe gjithe students: ")
    print(file.read())

######################################

print(" Regjistrimi i nxenesve ")

while True:
    emri = input("Shkruaj emrin (ose 'stop' per dalje): ")

    if emri == "stop":
        break

    with open("nxenesit.txt", "a+") as file:
        file.write(emri + "\n")
    
print("\nLista e te gjithe nxenesve: ")

with open("nxenesit.txt", "a+") as file:
    file.seek(0)
    print(file.read())

#############################################

with open("students.txt", "r+") as file:
    content = file.read()
    print("Para ndryshimit: ")
    print(content)

    file.seek(0)
    file.write("Lista e perditesuar:\n" + content)

    file.seek(0)
    print("\nPas ndryshimit: ")
    print(file.read())

#############################################

print(" Perditeso listen ")

with open("nxenesit.txt", "r+") as file:
    permbajtja = file.read()
        
    file.seek(0)
    file.write("Lista e nxenesve:\n" + permbajtja)

    file.seek(0)
    print(file.read())

##############################################

with open("students.txt", "r") as file:
    rreshtat = file.readlines()

rreshtat_re = []

for rreshti in rreshtat:
    emer_i_ri = rreshti.strip().capitalize()
    rreshtat_re.append(emer_i_ri + "\n")

with open("students.txt", "w") as file:
    file.writelines(rreshtat_re)

