menu = {
    "pizza": 12.50,
    "soep": 6.00,
    "pasta": 11.00,
    "salade": 8.50,
    "ijs": 4.50
}


def toon_menu():
    print("\n----- MENU -----")
    for gerecht, prijs in menu.items():
        print(f"{gerecht:<10} €{prijs:.2f}")
    print()


def doe_bestelling():
    bestelling = input("Wat wilt u bestellen? ").lower()

    if bestelling in menu:
        print(f"{bestelling} wordt besteld.")
        print(f"Prijs: €{menu[bestelling]:.2f}")
    else:
        print("Dit gerecht staat niet op het menu.")


print("Welkom bij jared's pizzaria")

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