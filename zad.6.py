import time

sekundy = int(input("Podaj liczbę sekund: "))

for i in range(sekundy, 0, -1):
    print(i)
    time.sleep(1)

print("Koniec")
