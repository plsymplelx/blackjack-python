import random

KOLORY = ["♥", "♦", "♣", "♠"]
REPREZENTACJE = [
    "2",
    "3",
    "4",
    "5",
    "6",
    "7",
    "8",
    "9",
    "10",
    "J",
    "Q",
    "K",
    "A",
]
WARTOSCI = {
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
    "10": 10,
    "J": 10,
    "Q": 10,
    "K": 10,
    "A": 11,
}


def stworz_talie():
    talia = [
        {"reprezentacja": rep, "kolor": kol}
        for rep in REPREZENTACJE
        for kol in KOLORY
    ]
    random.shuffle(talia)
    return talia


def oblicz_wartosc(reka):
    punkty = sum(WARTOSCI[karta["reprezentacja"]] for karta in reka)
    asy = sum(1 for karta in reka if karta["reprezentacja"] == "A")

    while punkty > 21 and asy:
        punkty -= 10
        asy -= 1

    jest_miekka = asy > 0
    return punkty, jest_miekka


def pokaz_reke(reka, ukryj_pierwsza=False):
    if ukryj_pierwsza:
        return f"[Ukryta Karta], " + ", ".join(
            f"{k['reprezentacja']}{k['kolor']}" for k in reka[1:]
        )
    return ", ".join(f"{k['reprezentacja']}{k['kolor']}" for k in reka)


def formatuj_punkty(punkty, jest_miekka):
    if jest_miekka:
        return f"{punkty - 10} lub {punkty}"
    return str(punkty)


def graj_blackjack():
    print("=== WITAJ W BLACKJACKU! ===")

    while True:
        talia = stworz_talie()
        gracz = [talia.pop(), talia.pop()]
        krupier = [talia.pop(), talia.pop()]
        przegrana_gracza = False

        # Tura Gracza
        while True:
            punkty_gracza, miekka_gracz = oblicz_wartosc(gracz)

            print("\n--- Twoja Tura ---")
            print(f"Krupier pokazuje: {pokaz_reke(krupier, ukryj_pierwsza=True)}")
            print(
                f"Twoje karty: {pokaz_reke(gracz)} (Suma: {formatuj_punkty(punkty_gracza, miekka_gracz)})"
            )

            if punkty_gracza == 21:
                print("Masz 21 punktów!")
                break
            elif punkty_gracza > 21:
                print("Fura! Przekroczyłeś 21. Przegrywasz!")
                przegrana_gracza = True
                break

            ruch = input("Chcesz dobrać kartę (d) czy spasować (s)? ").lower()
            if ruch == "d":
                gracz.append(talia.pop())
            elif ruch == "s":
                break
            else:
                print("Niepoprawny wybór. Wpisz 'd' lub 's'.")

        # Jeśli gracz przekroczył 21, krupier nie musi już grać
        if not przegrana_gracza:
            punkty_gracza, _ = oblicz_wartosc(gracz)
            punkty_krupiera, miekka_krupier = oblicz_wartosc(krupier)

            print("\n--- Tura Krupiera ---")
            print(
                f"Karty krupiera: {pokaz_reke(krupier)} (Suma: {formatuj_punkty(punkty_krupiera, miekka_krupier)})"
            )

            while punkty_krupiera < 17:
                print("Krupier dobiera kartę...")
                krupier.append(talia.pop())
                punkty_krupiera, miekka_krupier = oblicz_wartosc(krupier)
                print(
                    f"Karty krupiera: {pokaz_reke(krupier)} (Suma: {formatuj_punkty(punkty_krupiera, miekka_krupier)})"
                )

            # Wyniki
            print("\n=== WYNIK KOŃCOWY ===")
            print(f"Twój wynik: {punkty_gracza}")
            print(f"Wynik krupiera: {punkty_krupiera}")

            if punkty_krupiera > 21:
                print("Krupier przekroczył 21! Wygrywasz!")
            elif punkty_gracza > punkty_krupiera:
                print("Wygrywasz!")
            elif punkty_gracza < punkty_krupiera:
                print("Krupier wygrywa!")
            else:
                print("Remis (Push)!")

        # Zapytanie o ponowną grę
        print("\n-------------------------------")
        ponownie = input("Chcesz zagrać jeszcze raz? (t/n): ").lower()
        if ponownie != "t":
            print("Dzięki za grę! Do zobaczenia.")
            break


if __name__ == "__main__":
    graj_blackjack()
