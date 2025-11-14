import random

def generuj_prognoze(miasto):
    temperatury = random.randint(-10, 35)
    warunki_lista = ["Słonecznie", "Deszczowo", "Zachmurzenie"]
    warunki = random.choice(warunki_lista)

    return {
        "miasto": miasto,
        "temperatura": temperatury,
        "warunki": warunki
    }


def pokaz_prognozy(lista_miast):
    prognozy = []
    print("\n=== PROGNOZY DLA MIAST ===")
    print(f"{'Miasto':15}{'Temp (°C)':12} {'Warunki'}")
    print("-" * 40)

    for miasto in lista_miast:
        p = generuj_prognoze(miasto)
        prognozy.append(p)
        print(f"{p['miasto']:15}{p['temperatura']:12} {p['warunki']}")

    return prognozy

def analiza_danych(prognozy):
    temperatury = [p["temperatura"] for p in prognozy]

    srednia = sum(temperatury) / len(temperatury)
    max_temp = max(prognozy, key=lambda x: x["temperatura"])
    min_temp = min(prognozy, key=lambda x: x["temperatura"])

    print("\n=== ANALIZA DANYCH ===")
    print(f"Średnia temperatura: {srednia:.2f}°C")
    print(f"Najwyższa temperatura: {max_temp['temperatura']}°C ({max_temp['miasto']})")
    print(f"Najniższa temperatura: {min_temp['temperatura']}°C ({min_temp['miasto']})")

    return srednia, max_temp, min_temp


def zapisz_do_pliku(prognozy, srednia, max_temp, min_temp):
    with open("raport.txt", "w", encoding="utf-8") as plik:

        plik.write("=== RAPORT POGODOWY ===\n\n")
        plik.write("Prognozy:\n")
        for p in prognozy:
            plik.write(f"{p['miasto']}: {p['temperatura']}°C, {p['warunki']}\n")

        plik.write("\n--- Analiza ---\n")
        plik.write(f"Średnia temperatura: {srednia:.2f}°C\n")
        plik.write(f"Najwyższa temperatura: {max_temp['temperatura']}°C ({max_temp['miasto']})\n")
        plik.write(f"Najniższa temperatura: {min_temp['temperatura']}°C ({min_temp['miasto']})\n")

    print("\nRaport zapisano do pliku **raport.txt**")


def main():

    miasta = input("Podaj miasta oddzielone przecinkami: ").split(",")
    miasta = [m.strip() for m in miasta]

    prognozy = pokaz_prognozy(miasta)

    srednia, max_temp, min_temp = analiza_danych(prognozy)

    zapisz_do_pliku(prognozy, srednia, max_temp, min_temp)


main()
