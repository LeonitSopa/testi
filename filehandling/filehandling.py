# with open("hello.txt", "w") as file:
#     file.write("Hello, World!\n")
#     file.write("Ky eshte rreshti i dyte ne filehandling.\n")
#     file.write("File Handling eshte nje prej pjeseve me te rendesishme ne programim! \n")

# print("File u ndertua dhe u plotesua me sukses!")

# ####################################

# with open("hello.txt", "r") as file:
#     content = file.read()
#     print(content)

# ####################################

# with open("hello.txt", "r") as file:
#     for line in file:
#         print(line.strip())

# ####################################

# with open("hello.txt", "a") as file:
#     file.write("\nKy rresht u shtua ne file me metoden append")

# print("Permbajtja u shtua me sukses")

# ###################################

# name = input("Shenoni emrin e studentit: ")
# age = input("Shenoni moshen e tij: ")

# with open("student_info.txt", "w") as file:
#     file.write(f"Emri: {name}\n")
#     file.write(f"Mosha: {age}\n")

# print("Te dhenat e studentit u ruajten me sukses!")

# ##################################

# with open("student_info.txt", "r") as file2:
#     content = file2.read()
#     print(content)

# ##################################

# with open("greeting.txt", "w") as file:
#     file.write("Une jam Ladi")
#     file.write("\nSot eshte data 14 Prill 2026")
#     file.write("\nMe pelqen te mesoj programim!")

# with open("greeting.txt", "r") as file:
#     numri = 1
#     for line in file:
#         print(f"{numri}. {line.strip()}")
#         numri+=1

# ##################################

# fruits = ["Apple", "Banana", "Cherry"]
# with open("fruits.txt", "w") as f:
#     for fruit in fruits:
#         f.write(fruit + "\n")
    
# with open("fruits.txt", "r") as file:
#     numri = 1
#     for line in file:
#         print(f"{numri}. {line.strip()}")
#         numri+=1

# ##################################

# with open("fruits.txt", "r") as f:
#     lines = f.readlines()
#     print(lines[1].strip())

# ##################################

# count = 0
# with open("fruits.txt", "r") as f:
#     for line in f:
#         count += 1
# print(f"Total rreshta: {count}")

# ##################################

# with open("fruits.txt", "r") as f:
#     permbajtja = f.read()
#     if "Orange" in permbajtja:
#         print("Found")
#     else:
#         print("Not Found")
#     with open("fruits.txt", "a") as file:
#         file.write("Orange\n")
    
# ##################################

# with open("hello.txt", "r") as f:
#     data = f.read()
#     words = data.split()
#     print(f"Numri total i fjaleve: {len(words)} fjale")

# ##################################

# teksti = input("Shkruaj emrin ose mbiemrin: ")
# lloji = input("A eshte emer apo mbiemer? (emer/mbiemer): ")

# if lloji == "emer":
#     with open("emri.txt", "a") as file:
#         file.write(teksti + "\n")
#     print("U ruajt ne emri.txt")

# elif lloji == "mbiemer":
#     with open("mbiemer.txt", "a") as file:
#         file.write(teksti + "\n")
#     print("U ruajt ne mbiemri.txt")

# else:
#     print("Zgjedhje e pavlefshme!")


###############################################################################################################################################################################################################################################
