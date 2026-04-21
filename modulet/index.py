import kalkulatori as k

print(k.shuma(5, 10))
print(k.zbritja(10, 5))
print(k.shumezimi(5, 10))
print(k.pjestimi(10, 5))
print(k.mbetja(10, 3))



a = int(input("Shkruani nje numer: "))
b = int(input("Shkruani nje numer tjeter: "))
operatori = input("Shkruani operatorin (+, -, *, /, %): ")
if operatori == "+":
    print(k.shuma(a,b))
elif operatori == "-":
    print(k.zbritja(a,b))
elif operatori == "*":
    print(k.shumezimi(a,b))
elif operatori == "/":
    print(k.pjestimi(a,b))
elif operatori == "%":
    print(k.mbetja(a,b))
else:
    print("Operatori i pavlefshem.")