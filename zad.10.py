import random
import math

a = int(input("Podaj początek przedziału: "))
b = int(input("Podaj koniec przedziału: "))

lista = []
for i in range(10):
    lista.append(random.randint(a, b))

krotka = tuple(lista)
print(krotka)

iloczyn = 1
for x in krotka:
    iloczyn = iloczyn*x

srednia = math.pow(iloczyn, 1/10)
print(f"Średnia geometryczna to {srednia}")
