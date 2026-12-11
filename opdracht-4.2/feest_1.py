while True:
    print("welkom bij ons feestje")
    nummer = input("kies je optie: ")

    match nummer:
        case "1":
            input ("wie hebben zich laatst aangemeld?")
            

        case "2":
             aanmeldingen = ['jared', 'jens', 'eve', 'adam']
             for aanmeldingen in aanmeldingen:
                print(f"{aanmeldingen} is aangemeld")


                











        case "8":
            print("einde programma")
            break
        case _:
            print("ongeldige input")



                                            # List met gekochte items
                                            #inventory = ["Sword", "Potion", "Potion"]

                                            # Tuple met productinformatie
                                            #weapon = ("Sword", 50, 20)

                                            # Set met unieke achievements
                                            #achievements = {"First Purchase", "Big Spender"}