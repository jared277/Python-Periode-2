while True:
    print("welkom bij ons feestje")
    nummer = input("kies je optie: ")

    match nummer:
        case "1":
           namen = input ("wie hebben zich laatst aangemeld?")
           for naam in namen.split(","):
             namen.add(naam.strip())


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