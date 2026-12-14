menu = {
    "pizza": 12.50,
    "soep": 6.00,
    "pasta": 11.00,
    "salade": 8.50,
    "ijs": 4.50
}


def toon_menu():
    print("\n========== MENU ==========")

    for gerecht, prijs in menu.items():
        print(f"{gerecht.capitalize():15} €{prijs:.2f}")

    print("==========================\n")


def doe_bestelling():
    bestelling = input("Wat wilt u bestellen? ").lower()

    if bestelling in menu:
        print(f"U heeft {bestelling} besteld.")
        print(f"De prijs is €{menu[bestelling]:.2f}")
    else:
        print("Dit gerecht staat helaas niet op het menu.")


print("Welkom bij Restaurant ChatGPT!")

while True:
    print("\n========== HOOFDMENU ==========")
    print("1 - Toon het menu")
    print("2 - Doe een bestelling")
    print("3 - Rond de bestelling af")

    keuze = input("Maak uw keuze: ")

    if keuze == "1":
        toon_menu()

    elif keuze == "2":
        doe_bestelling()

    elif keuze == "3":
        print("Bedankt voor uw bezoek!")
        print("Tot ziens!")
        break

    else:
        print("Ongeldige invoer. Kies 1, 2 of 3.")
        menu = {
    "pizza": (12.50, 15),
    "soep": (6.00, 10),
    "pasta": (11.00, 20),
    "salade": (8.50, 5),
    "ijs": (4.50, 2)
}


def toon_menu():
    print("\n========== MENU ==========")

    for gerecht, gegevens in menu.items():
        prijs = gegevens[0]
        tijd = gegevens[1]

        print(f"{gerecht.capitalize():15} €{prijs:.2f} - {tijd} minuten")

    print("==========================\n")


def doe_bestelling():
    bestelling = input("Wat wilt u bestellen? ").lower()

    if bestelling in menu:
        prijs = menu[bestelling][0]
        tijd = menu[bestelling][1]

        print(f"U heeft {bestelling} besteld.")
        print(f"Prijs: €{prijs:.2f}")
        print(f"Bereidingstijd: {tijd} minuten")

    else:
        print("Dit gerecht staat helaas niet op het menu.")


print("Welkom bij Restaurant ChatGPT!")

while True:
    print("\n========== HOOFDMENU ==========")
    print("1 - Toon het menu")
    print("2 - Doe een bestelling")
    print("3 - Rond de bestelling af")

    keuze = input("Maak uw keuze: ")

    if keuze == "1":
        toon_menu()

    elif keuze == "2":
        doe_bestelling()

    elif keuze == "3":
        print("Bedankt voor uw bezoek!")
        break

    else:
        print("Ongeldige invoer.")
        menu = {
    "pizza": (12.50, 15),
    "soep": (6.00, 10),
    "pasta": (11.00, 20),
    "salade": (8.50, 5),
    "ijs": (4.50, 2)
}

bestellingen = []


def toon_menu():
    print("\n========== MENU ==========")

    for gerecht, gegevens in menu.items():
        print(f"{gerecht.capitalize():15} €{gegevens[0]:.2f}")

    print("==========================\n")


def doe_bestelling():
    bestelling = input("Wat wilt u bestellen? ").lower()

    if bestelling in menu:
        prijs = menu[bestelling][0]

        bestellingen.append(bestelling)

        print(f"{bestelling.capitalize()} is toegevoegd aan uw bestelling.")
        print(f"Prijs: €{prijs:.2f}")

    else:
        print("Dit gerecht staat niet op het menu.")


def rond_bestelling_af():
    totaal = 0

    print("\n========== UW BESTELLING ==========")

    if len(bestellingen) == 0:
        print("U heeft niets besteld.")

    else:
        for gerecht in bestellingen:
            prijs = menu[gerecht][0]

            print(f"{gerecht.capitalize():15} €{prijs:.2f}")

            totaal += prijs

    print("-----------------------------------")
    print(f"Totaalbedrag: €{totaal:.2f}")
    print("Bedankt voor uw bestelling!")


print("Welkom bij Restaurant ChatGPT!")

while True:
    print("\n1 - Toon het menu")
    print("2 - Doe een bestelling")
    print("3 - Rond de bestelling af")

    keuze = input("Maak uw keuze: ")

    if keuze == "1":
        toon_menu()

    elif keuze == "2":
        doe_bestelling()

    elif keuze == "3":
        rond_bestelling_af()
        break

    else:
        print("Ongeldige invoer.")
        menu = {
    "pizza": (12.50, 15),
    "soep": (6.00, 10),
    "pasta": (11.00, 20),
    "salade": (8.50, 5),
    "ijs": (4.50, 2)
}

bestellingen = []


def toon_menu():
    print("\n========== MENU ==========")

    for gerecht, gegevens in menu.items():
        print(f"{gerecht.capitalize():15} €{gegevens[0]:.2f}")

    print("==========================\n")


def doe_bestelling():
    bestelling = input("Wat wilt u bestellen? ").lower()

    if bestelling in menu:
        bestellingen.append(bestelling)

        print(f"{bestelling.capitalize()} is toegevoegd aan uw bestelling.")
        print(f"Prijs: €{menu[bestelling][0]:.2f}")

    else:
        print("Dit gerecht staat niet op het menu.")


def toon_bestelling():
    print("\n========== BESTELLING TOT NU TOE ==========")

    totaal = 0

    if len(bestellingen) == 0:
        print("U heeft nog niets besteld.")

    else:
        for gerecht in bestellingen:
            prijs = menu[gerecht][0]

            print(f"{gerecht.capitalize():15} €{prijs:.2f}")

            totaal += prijs

    print("-------------------------------------------")
    print(f"Totaal: €{totaal:.2f}")


print("Welkom bij Restaurant ChatGPT!")

while True:
    print("\n========== HOOFDMENU ==========")
    print("1 - Toon het menu")
    print("2 - Doe een bestelling")
    print("3 - Rond de bestelling af")
    print("4 - Toon bestelling tot nu toe")

    keuze = input("Maak uw keuze: ")

    if keuze == "1":
        toon_menu()

    elif keuze == "2":
        doe_bestelling()

    elif keuze == "3":
        toon_bestelling()
        print("Bedankt voor uw bestelling!")
        break

    elif keuze == "4":
        toon_bestelling()

    else:
        print("Ongeldige invoer.")
        menu = {
    "pizza": (12.50, 15),
    "soep": (6.00, 10),
    "pasta": (11.00, 20),
    "salade": (8.50, 5),
    "ijs": (4.50, 2)
}

bestellingen = {}


def toon_menu():
    print("\n========== MENU ==========")

    for gerecht, gegevens in menu.items():
        print(f"{gerecht.capitalize():15} €{gegevens[0]:.2f}")

    print("==========================\n")


def doe_bestelling():
    bestelling = input("Wat wilt u bestellen? ").lower()

    if bestelling in menu:

        try:
            aantal = int(input("Hoeveel porties wilt u? "))

            if aantal <= 0:
                print("Voer een aantal groter dan 0 in.")
                return

            if bestelling in bestellingen:
                bestellingen[bestelling] += aantal

            else:
                bestellingen[bestelling] = aantal

            prijs = menu[bestelling][0]
            totaal = prijs * aantal

            print(f"{aantal}x {bestelling} toegevoegd aan uw bestelling.")
            print(f"Prijs: €{totaal:.2f}")

        except ValueError:
            print("Voer een geldig aantal in.")

    else:
        print("Dit gerecht staat niet op het menu.")


def toon_bestelling():
    print("\n========== UW BESTELLING ==========")

    totaal = 0

    if len(bestellingen) == 0:
        print("U heeft nog niets besteld.")

    else:
        for gerecht, aantal in bestellingen.items():

            prijs = menu[gerecht][0]
            subtotaal = prijs * aantal

            print(f"{aantal}x {gerecht.capitalize():12} €{subtotaal:.2f}")

            totaal += subtotaal

    print("-----------------------------------")
    print(f"Totaalbedrag: €{totaal:.2f}")


print("Welkom bij Restaurant ChatGPT!")

while True:
    print("\n========== HOOFDMENU ==========")
    print("1 - Toon het menu")
    print("2 - Doe een bestelling")
    print("3 - Rond de bestelling af")
    print("4 - Toon bestelling tot nu toe")

    keuze = input("Maak uw keuze: ")

    if keuze == "1":
        toon_menu()

    elif keuze == "2":
        doe_bestelling()

    elif keuze == "3":
        toon_bestelling()
        print("Bedankt voor uw bestelling!")
        break

    elif keuze == "4":
        toon_bestelling()

    else:
        print("Ongeldige invoer.")
        menu = {
    "pizza": (12.50, 15),
    "soep": (6.00, 10),
    "pasta": (11.00, 20),
    "salade": (8.50, 5),
    "ijs": (4.50, 2)
}

bestellingen = {}

uitverkocht = {"pizza", "soep"}


def toon_menu():
    print("\n========== MENU ==========")

    for gerecht, gegevens in menu.items():

        prijs = gegevens[0]

        if gerecht in uitverkocht:
            print(f"{gerecht.capitalize():15} €{prijs:.2f} - UITVERKOCHT")

        else:
            print(f"{gerecht.capitalize():15} €{prijs:.2f}")

    print("==========================\n")


def doe_bestelling():
    bestelling = input("Wat wilt u bestellen? ").lower()

    if bestelling not in menu:
        print("Dit gerecht staat niet op het menu.")

    elif bestelling in uitverkocht:
        print("Sorry, dit gerecht is momenteel uitverkocht.")

    else:

        try:
            aantal = int(input("Hoeveel porties wilt u? "))

            if aantal <= 0:
                print("Voer een aantal groter dan 0 in.")
                return

            if bestelling in bestellingen:
                bestellingen[bestelling] += aantal

            else:
                bestellingen[bestelling] = aantal

            prijs = menu[bestelling][0]
            totaal = prijs * aantal

            print(f"{aantal}x {bestelling} toegevoegd aan uw bestelling.")
            print(f"Prijs: €{totaal:.2f}")

        except ValueError:
            print("Voer een geldig aantal in.")


def toon_bestelling():
    print("\n========== UW BESTELLING ==========")

    totaal = 0

    if len(bestellingen) == 0:
        print("U heeft nog niets besteld.")

    else:

        for gerecht, aantal in bestellingen.items():

            prijs = menu[gerecht][0]
            subtotaal = prijs * aantal

            print(f"{aantal}x {gerecht.capitalize():12} €{subtotaal:.2f}")

            totaal += subtotaal

    print("-----------------------------------")
    print(f"Totaalbedrag: €{totaal:.2f}")


print("Welkom bij Restaurant ChatGPT!")

while True:
    print("\n========== HOOFDMENU ==========")
    print("1 - Toon het menu")
    print("2 - Doe een bestelling")
    print("3 - Rond de bestelling af")
    print("4 - Toon bestelling tot nu toe")

    keuze = input("Maak uw keuze: ")

    if keuze == "1":
        toon_menu()

    elif keuze == "2":
        doe_bestelling()

    elif keuze == "3":
        toon_bestelling()
        print("Bedankt voor uw bestelling!")
        print("Tot ziens!")
        break

    elif keuze == "4":
        toon_bestelling()

    else:
        print("Ongeldige invoer.")