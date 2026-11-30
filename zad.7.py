import datetime

miesiace = ["stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca", "lipca", "sierpnia", "września", "października", "listopada", "grudnia"]

dzis = datetime.date.today()
lab = datetime.date(2026, 11, 23)
kolokwium = datetime.date(2026, 12, 17)

dni_od_lab = (dzis - lab).days
dni_do_kolokwium = (kolokwium - dzis).days

print(f"Dzisiaj jest {dzis.day} {miesiace[dzis.month-1]} {dzis.year}")
print(f"Od ostatnich laboratoriów ({lab.day} {miesiace[lab.month-1]}) minęło {dni_od_lab} dni")
print(f"Do kolokwium ({kolokwium.day} {miesiace[kolokwium.month-1]}) zostało {dni_do_kolokwium} dni")
