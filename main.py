"""
MAIN - Utils Toolkit
Programma demo che usa tutti i moduli
Creato: Giorno 11
"""

# ═══════════════════════════════════════════════════════════
# IMPORT - Importiamo i nostri moduli personalizzati
# ═══════════════════════════════════════════════════════════

import text_utils  # Funzioni per testo
import number_utils  # Funzioni per numeri
import date_utils  # Funzioni per date


# ═══════════════════════════════════════════════════════════
# FUNZIONI MENU
# ═══════════════════════════════════════════════════════════


def mostra_menu():
    """Mostra menu principale"""
    print("\n" + "=" * 50)
    print("🧰 UTILS TOOLKIT - DEMO")
    print("=" * 50)
    print("\n📝 TEXT UTILS:")
    print("  1. Pulisci testo")
    print("  2. Conta parole")
    print("  3. Estrai hashtags")
    print("\n🔢 NUMBER UTILS:")
    print("  4. Controlla numero primo")
    print("  5. Statistiche lista numeri")
    print("  6. Genera numeri casuali")
    print("\n📅 DATE UTILS:")
    print("  7. Data di oggi")
    print("  8. Giorni a data futura")
    print("  9. È weekend?")
    print("\n  0. Esci")
    print("=" * 50)


def demo_text_utils():
    """Demo funzioni text_utils"""
    print("\n--- DEMO TEXT UTILS ---")

    # Pulisci testo
    testo = input("\nInserisci testo da pulire: ")
    pulito = text_utils.pulisci_testo(testo)
    print(f"✅ Risultato: '{pulito}'")

    # Conta parole
    frequenze = text_utils.conta_parole(testo)
    print(f"\n📊 Frequenze parole:")
    for parola, count in frequenze.items():
        print(f"   '{parola}': {count}")

    # Estrai hashtags
    hashtags = text_utils.estrai_hashtags(testo)
    if hashtags:
        print(f"\n🏷️ Hashtags trovati: {hashtags}")
    else:
        print("\n🏷️ Nessun hashtag trovato")


def demo_number_utils():
    """Demo funzioni number_utils"""
    print("\n--- DEMO NUMBER UTILS ---")

    # Numero primo
    num = int(input("\nInserisci numero da controllare: "))
    if number_utils.is_primo(num):
        print(f"✅ {num} è PRIMO")
    else:
        print(f"❌ {num} NON è primo")

    # Statistiche
    print("\nInserisci lista numeri separati da spazio (es: 10 20 30)")
    numeri_str = input("Numeri: ")
    numeri = [int(n) for n in numeri_str.split()]  # Converti in lista int

    stats = number_utils.statistiche(numeri)
    print(f"\n📊 Statistiche:")
    print(f"   Media: {stats['media']:.2f}")
    print(f"   Min: {stats['min']}")
    print(f"   Max: {stats['max']}")
    print(f"   Somma: {stats['somma']}")
    print(f"   Conteggio: {stats['count']}")


def demo_date_utils():
    """Demo funzioni date_utils"""
    print("\n--- DEMO DATE UTILS ---")

    # Data oggi
    oggi = date_utils.data_oggi()
    print(f"\n📅 Oggi: {oggi}")

    # È weekend?
    if date_utils.e_weekend():
        print("🎉 È WEEKEND!")
    else:
        print("💼 Giorno feriale")

    # Giorni a data futura
    print("\nInserisci data futura (formato YYYY-MM-DD, es: 2025-12-25)")
    data = input("Data: ")
    try:
        giorni = date_utils.giorni_a(data)
        if giorni > 0:
            print(f"⏰ Mancano {giorni} giorni")
        elif giorni < 0:
            print(f"⏰ Sono passati {abs(giorni)} giorni")
        else:
            print(f"⏰ È oggi!")
    except:
        print("❌ Formato data non valido")


def demo_random():
    """Demo generazione numeri casuali"""
    print("\n--- GENERA NUMERI CASUALI ---")

    quanti = int(input("\nQuanti numeri generare? "))
    min_val = int(input("Valore minimo: "))
    max_val = int(input("Valore massimo: "))

    numeri = number_utils.genera_random(quanti, min_val, max_val)
    print(f"\n🎲 Numeri generati: {numeri}")


# ═══════════════════════════════════════════════════════════
# MAIN - Entry point del programma
# ═══════════════════════════════════════════════════════════


def main():
    """Funzione principale - loop menu"""

    while True:
        mostra_menu()

        scelta = input("\nScegli opzione (0-9): ")

        if scelta == "1":
            demo_text_utils()

        elif scelta == "2":
            testo = input("\nInserisci testo: ")
            freq = text_utils.conta_parole(testo)
            print(f"📊 {freq}")

        elif scelta == "3":
            testo = input("\nInserisci testo con hashtags: ")
            tags = text_utils.estrai_hashtags(testo)
            print(f"🏷️ {tags}")

        elif scelta == "4":
            num = int(input("\nInserisci numero: "))
            primo = number_utils.is_primo(num)
            print(f"✅ Primo: {primo}")

        elif scelta == "5":
            demo_number_utils()

        elif scelta == "6":
            demo_random()

        elif scelta == "7":
            print(f"\n📅 {date_utils.data_oggi()}")

        elif scelta == "8":
            demo_date_utils()

        elif scelta == "9":
            weekend = date_utils.e_weekend()
            print(f"\n🎉 Weekend: {weekend}")

        elif scelta == "0":
            print("\n👋 Ciao! A presto!")
            break

        else:
            print("\n❌ Opzione non valida")

        input("\n[Premi INVIO per continuare]")


# ═══════════════════════════════════════════════════════════
# ENTRY POINT - Esegue main() solo se file lanciato direttamente
# ═══════════════════════════════════════════════════════════

if __name__ == "__main__":
    main()
