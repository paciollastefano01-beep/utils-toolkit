"""
NUMBER UTILS - Utils Toolkit
Modulo con funzioni utili per operazioni numeriche
Creato: Giorno 11
"""

import random


def is_primo(n):
    """
    Controlla se un numero è primo

    Numero primo = divisibile solo per 1 e se stesso
    Es: 2, 3, 5, 7, 11, 13...

    Esempio:
    >>> is_primo(7)
    True
    >>> is_primo(8)
    False
    """
    # Numeri <= 1 non sono primi
    if n <= 1:
        return False

    # 2 è l'unico numero primo pari
    if n == 2:
        return True

    if n % 2 == 0:
        return False
    # Controlla divisibilità da 3 fino a radice quadrata di n
    # (ottimizzazione: non serve controllare oltre √n)

    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def statistiche(numeri):
    """
    Calcola statistiche base su lista di numeri

    Ritorna dizionario con: media, minimo, massimo, somma, count

    Esempio:
    >>> statistiche([10, 20, 30, 40])
    {'media': 25.0, 'min': 10, 'max': 40, 'somma': 100, 'count': 4}
    """

    if not numeri:
        return None

    somma = sum(numeri)  # funzione built-in python
    count = len(numeri)
    media = somma / count

    return {
        "media": media,
        "min": min(numeri),  # funzione built in
        "max": max(numeri),
        "somma": somma,
        "count": count,
    }


def genera_random(quanti, min_val=1, max_val=100):
    """
    Genera lista di numeri casuali

    Parametri:
    - quanti: quanti numeri generare
    - min_val: valore minimo (default 1)
    - max_val: valore massimo (default 100)

    Esempio:
    >>> genera_random(5, 1, 10)
    [3, 7, 2, 9, 5]  # (numeri casuali, ogni esecuzione diversa)
    """

    numeri_casuali = []

    for _ in range(quanti):
        # random.randint(a, b) → numero casuale tra a e b (inclusi)
        numero = random.randint(min_val, max_val)
        numeri_casuali.append(numero)

    return numeri_casuali


# TEST del modulo

if __name__ == "__main__":
    print("=== TEST NUMBER UTILS ===\n")

    # Test 1: is_primo
    print("Test numeri primi:")
    for num in [2, 3, 4, 7, 10, 11]:
        print(f"  is_primo({num}) --> {is_primo(num)}")
    print()

    # Test 2: statistiche
    dati = [10, 20, 30, 40, 50]
    print(f"statistiche({dati})")
    print(f"--> {statistiche(dati)}")
    print()

    # Test 3: genera_random
    print("genera random(8, 1, 20)")
    print(f"--> {genera_random(8, 1, 20)}")
