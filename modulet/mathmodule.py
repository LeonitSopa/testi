import math

print(math.sqrt(16))
print(math.pow(9, 2))
print(round(6.7))
print(math.floor(78.88))
print(math.ceil(91.02))

a = int(input("Shkruani nje numer: "))
print("Rrena katrore e numrit te pare eshte:", math.sqrt(a))
print("Numri i pare ne fuqine 2 eshte:", math.pow(a, 2))
if a == 0:
    print("Numri eshte zero, nuk mund te behet rrenja katrore.")
elif a < 0:
    print("Numri eshte negativ, nuk mund te behet rrenja katrore.")

