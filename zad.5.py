import random

lista = list(range(1, 50))
print(lista)

print(f"Wylosowane liczby to {random.sample(lista, 6)}")
