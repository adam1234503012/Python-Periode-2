aanmeldingen = set()  # Elke naam komt maar een keer voor.
playlist = []  # Lijst met tuples (artiest, titel), in volgorde van toevoegen.
status = {}  # Per naam bewaren we de tuple (betaald, aanwezig).


def toon_menu():
    print("\n=== Schoolfeest ===")
    print("1. Aanmeldingen registreren")
    print("2. Aanmeldingen bekijken")
    print("3. Nummer toevoegen aan de playlist")
    print("4. Playlist bekijken")
    print("5. Betaling verwerken")
    print("6. Aanwezigheid verwerken")
    print("7. Status bekijken")
    print("8. Programma afsluiten")


def zoek_naam(invoer):
    # Gebruik bij een bekende naam de spelling van de eerste aanmelding.
    naam = invoer.strip()
    for bekende_naam in aanmeldingen:
        if bekende_naam.lower() == naam.lower():
            return bekende_naam
    return naam


def registreer_aanmeldingen():
    invoer = input("Wie wil je aanmelden? Zet een komma tussen de namen. ")
    if not invoer.replace(",", "").strip():
        print("Vul minstens één naam in.")
        return

    for deel in invoer.split(","):
        naam = zoek_naam(deel)
        if not naam:
            continue
        if naam in aanmeldingen:
            print(f"{naam} is al aangemeld.")
        else:
            aanmeldingen.add(naam)
            status[naam] = (False, False)
            print(f"{naam} is aangemeld.")


def bekijk_aanmeldingen():
    if not aanmeldingen:
        print("Er zijn nog geen aanmeldingen.")
        return

    print("Aanmeldingen")
    for naam in sorted(aanmeldingen, key=str.lower):
        print(naam)


def voeg_nummer_toe():
    titel = input("Wat is de titel van het nummer? ").strip()
    artiest = input("Wie is de artiest? ").strip()
    if not titel or not artiest:
        print("Vul zowel de titel als de artiest in.")
        return

    playlist.append((artiest, titel))
    print(f"{artiest} - {titel} is toegevoegd.")


def bekijk_playlist():
    if not playlist:
        print("De playlist is nog leeg.")
        return

    print("Playlist")
    for artiest, titel in playlist:
        print(f"{artiest} - {titel}")


def vraag_aangemelde_naam(vraag):
    naam = zoek_naam(input(vraag))
    if not naam:
        print("Vul een naam in.")
        return None
    if naam not in aanmeldingen:
        print(f"{naam} is niet aangemeld.")
        return None
    return naam


def verwerk_betaling():
    naam = vraag_aangemelde_naam("Voor wie is er betaald? ")
    if naam is None:
        return

    # Een tuple kun je niet aanpassen. We vervangen hem en bewaren de aanwezigheid.
    betaald, aanwezig = status[naam]
    if betaald:
        print(f"{naam} heeft al betaald.")
    else:
        status[naam] = (True, aanwezig)
        print(f"De betaling van {naam} is verwerkt.")


def verwerk_aanwezigheid():
    naam = vraag_aangemelde_naam("Wie is er aangekomen? ")
    if naam is None:
        return

    betaald, aanwezig = status[naam]
    if aanwezig:
        print(f"{naam} is al aanwezig.")
    else:
        status[naam] = (betaald, True)
        print(f"{naam} is nu aanwezig.")


def bekijk_status():
    naam = vraag_aangemelde_naam("Van wie wil je de status zien? ")
    if naam is None:
        return

    betaald, aanwezig = status[naam]
    print(f"{naam} is aangemeld.")
    print("Betaald:", "ja" if betaald else "nee")
    print("Aanwezig:", "ja" if aanwezig else "nee")


def einde_programma():
    print("Het programma is afgesloten. Tot ziens!")


def main():
    while True:
        toon_menu()
        keuze = input("Kies een optie (1-8): ").strip()

        match keuze:
            case "1":
                registreer_aanmeldingen()
            case "2":
                bekijk_aanmeldingen()
            case "3":
                voeg_nummer_toe()
            case "4":
                bekijk_playlist()
            case "5":
                verwerk_betaling()
            case "6":
                verwerk_aanwezigheid()
            case "7":
                bekijk_status()
            case "8":
                einde_programma()
                break
            case _:
                print("Ongeldige keuze. Kies een nummer van 1 tot en met 8.")


if __name__ == "__main__":
    main()
