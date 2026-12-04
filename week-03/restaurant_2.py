menu = {
    "pizza": (12.50, 15),
    "soep": (6.00, 10),
    "pasta": (11.00, 20),
    "salade": (8.50, 5),
    "ijs": (4.50, 2)
}


def toon_menu():
    print("\n----- MENU -----")
    for gerecht, gegevens in menu.items():
        prijs = gegevens[0]
        bereidingstijd = gegevens[1]
        print(f"{gerecht:<10} €{prijs:.2f} - {bereidingstijd} minuten")
    print()


def doe_bestelling():
    bestelling = input("Wat wilt u bestellen? ").lower()

    if bestelling in menu:
        prijs = menu[bestelling][0]
        bereidingstijd = menu[bestelling][1]

        print(f"{bestelling} wordt besteld.")
        print(f"Prijs: €{prijs:.2f}")
        print(f"Bereidingstijd: {bereidingstijd} minuten")
    else:
        print("Dit gerecht staat niet op het menu.")


print("Welkom bij Restaurant JouwNaam!")

while True:
    print("\n----- HOOFDMENU -----")
    print("1 - Toon het menu")
    print("2 - Doe een bestelling")
    print("3 - Rond de bestelling af")

    keuze = input("Maak uw keuze: ")

    if keuze == "1":
        toon_menu()

    elif keuze == "2":
        doe_bestelling()

    elif keuze == "3":
        print("Bedankt voor uw bestelling!")
        break

    else:
        print("Ongeldige invoer. Probeer opnieuw.")