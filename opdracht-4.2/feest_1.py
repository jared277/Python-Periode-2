aanmeldingen = ['jared', 'jens', 'eve', 'adam']
playlist = [
    ("S3RL", "Pretty Rave Girl"),
    ("Da Tweekaz", "Jägermeister")
]
statussen = { "jared": (False, False),
             "eve": (False, False)}


while True:
    print("welkom bij ons feestje")
    print("1. Registreer aanmeldingen")
    print("2. Bekijk aanmeldingen")
    print("3. Voeg nummer toe aan playlist")
    print("4. Bekijk playlist")
    print("5. Verwerk betaling")
    print("6. Verwerk aanwezigheid")
    print("7. Bekijk status")
    print("8. Einde programma")


    nummer = input("kies je optie: ")

    match nummer:
        case "1":
           naam = input ("wie hebben zich laatst aangemeld?")
           for namen in naam.split (","):
               aanmeldingen.append(namen)


        case "2":
             for aanmeldingen in aanmeldingen:
                print(f"{aanmeldingen} is aangemeld")

        case "3":
            titel = input("Wat is de titel van het nummer? ")
            artiest = input("Wie is de artiest? ")
            playlist.append((artiest, titel))

        case "4":
         for artiest, titel in playlist:
          print(f"{artiest} - {titel}")

        case "5":
           naam = input("Voor wie is er betaald? ")
           if naam in aanmeldingen:
                betaald, aanwezig = statussen[naam]
                statussen[naam] = (True, aanwezig)
                print("Betaling verwerkt.")
           else:
                print("Deze persoon is niet aangemeld.")

        case "6":
         naam = input("Wie is aangekomen? ")

         if naam in aanmeldingen:
            betaald, aanwezig = statussen[naam]
            statussen[naam] = (betaald, True)
            print("Aanwezigheid verwerkt.")
         else:
            print("Deze persoon is niet aangemeld.")

        case "7":
         naam = input("Voor welke naam wil je de status zien? ")

         if naam in aanmeldingen:
            betaald, aanwezig = statussen[naam]

            print(f"{naam} is aangemeld")
            print(f"Betaald: {betaald}")
            print(f"Aanwezig: {aanwezig}")
         else:
            print(f"{naam} is niet aangemeld")

        case "8":
            print("einde programma")
            break
        case _:
            print("ongeldige input")
