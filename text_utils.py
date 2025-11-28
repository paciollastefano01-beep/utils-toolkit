"""
TEXT UTILS - Utils Toolkit
Modulo con funzioni utili per eaborazione testo
Creato: Giorno 11
"""


def pulisci_testo(testo):
    """
    Pulisce il testo: lowercase, rimuove spazi extra

    Esempio:
    >>> pulisci_testo("  CIAO  Mondo!   )
    'ciao mondo'
    """

    testo = testo.strip()  # Rimuove spazi inizio/fine
    testo.lower()  # Tutto minuscolo
    # Rimuove spazi multipli ( sostituisce 2+ spazi con 1)
    while "  " in testo:
        testo = testo.replace("  ", " ")
    return testo


def conta_parole(testo):
    """
    Conta frequenza di ogni parola nel testo

    Esempio:
    >>> conta_parole("ciao ciao mondo")
    {'ciao': 2, 'mondo': 1}
    """

    testo_pulito = pulisci_testo(testo)
    parole = testo_pulito.split()  # mette ogni parola in lista

    # Dizionario frequenze
    frequenze = {}
    for parola in parole:
        if parola in frequenze:
            frequenze[parola] += 1
        else:
            frequenze[parola] = 1

    return frequenze


def estrai_hashtags(testo):
    """
    Estrae tutti gli hashtag dal testo (#parola)

    Esempio:
    >>> estrai_hashtags("Amo #python e #coding!")
    ['#python', '#coding']
    """
    parole = testo.split()
    hashtags = []

    for parola in parole:
        if parola.startswith("#") and len(parola) > 1:
            # ✅ QUESTE DUE RIGHE DEVONO ESSERE INDENTATE (dentro il for)
            hashtag = parola.rstrip(".,!?;:")
            hashtags.append(hashtag.lower())

    return hashtags


# TEST del modulo (esegue solo se lanci questo file direttamente)
if __name__ == "__main__":
    print("=== TEST TEXT UTILS ===\n")

    # Test 1: pulisci_testo
    test1 = "  HELLO  Wordl!   "
    print(f"pulisci_testo('{test1}')")
    print(f"--> '{pulisci_testo(test1)}'")
    print()

    # Test 2: conta_parole
    test2 = "python è fantastico python è potente"
    print(f"conta_parole('{test2}')")
    print(f"→ {conta_parole(test2)}")
    print()

    # Test 3: estrai_hashtags
    test3 = "Sto imparando #Python #AI e #Coding!"
    print(f"estrai_hashtags('{test3}')")
    print(f"→ {estrai_hashtags(test3)}")
