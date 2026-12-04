menu = {
    "pizza": (12.50, 15),
    "soep": (6.00, 10),
    "pasta": (11.00, 20),
    "salade": (8.50, 5),
    "ijs": (4.50, 2)
}

bestellingen = []


def toon_menu():
    print(" ----- MENU -----")
    for gerecht, gegevens in menu.items():
        print(f"{gerecht:<10} €{gegevens[0]:.2f}")


def doe_bestelling():
    bestelling = input("Wat wilt u bestellen? ").lower()

    if bestelling in menu:
        bestellingen.append(bestelling)
        prijs = menu[bestelling][0]
        tijd = menu[bestelling][1]

        print(f"{bestelling} wordt besteld.")
        print(f"Prijs: €{prijs:.2f}")
        print(f"Bereidingstijd: {tijd} minuten")
    else:
        print("Dit gerecht staat niet op het menu.")


print("Welkom bij Restaurant JouwNaam!")

while True:
    print("\n1 - Toon menu")
    print("2 - Doe bestelling")
    print("3 - Rond bestelling af")

    keuze = input("Keuze: ")

    if keuze == "1":
        toon_menu()

    elif keuze == "2":
        doe_bestelling()

    elif keuze == "3":
        totaal = 0

        print("\nUw bestelling:")
        for gerecht in bestellingen:
            print("-", gerecht)
            totaal += menu[gerecht][0]

        print(f"Totaalbedrag: €{totaal:.2f}")
        print("Bedankt voor uw bestelling!")
        break

    else:
        print("Ongeldige invoer.")