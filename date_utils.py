"""
DATE UTILS - Utils Toolkit
Modulo con funzioni utili per date e orari
Creato: Giorno 11
"""

import datetime  # Modulo standard library per date/orari


def data_oggi():
    """
    Ritorna data di oggi formattata leggibile

    Formato: "11 Gennaio 2025, Sabato"

    Esempio:
    >>> data_oggi()
    '11 Gennaio 2025, Sabato'
    """

    oggi = datetime.date.today()

    # Nomi mesi in italiano
    mesi = [
        "Gennaio",
        "Febbraio",
        "Marzo",
        "Aprile",
        "Maggio",
        "Giugno",
        "Luglio",
        "Agosto",
        "Settembre",
        "Ottobre",
        "Novembre",
        "Dicembre",
    ]

    # Nomi giorni settimana in italiano
    giorni_settimana = [
        "Lunedì",
        "Martedì",
        "Mercoledì",
        "Giovedì",
        "Venerdì",
        "Sabato",
        "Domenica",
    ]

    # Estrai componenti
    giorno_numero = oggi.day
    mese_numero = oggi.month
    anno = oggi.year
    giorno_settimana_numero = oggi.weekday()

    # Componi stringa
    mese_nome = mesi[mese_numero - 1]  # perchè liste partono d a 0
    giorno_nome = giorni_settimana[giorno_settimana_numero]

    return f"{giorno_numero} {mese_nome} {anno}, {giorno_nome}"


def giorni_a(data_futura):
    """
    Calcola quanti giorni mancano a una data futura

    Parametri:
    - data_futura: stringa formato "YYYY-MM-DD" (es: "2025-01-20")

    Ritorna:
    - Numero di giorni (positivo se futuro, negativo se passato)

    Esempio:
    >>> giorni_a("2025-01-20")  # Supponi oggi sia 11 Gennaio
    9
    """
    oggi = datetime.date.today()

    # Converti stringa in oggetto data
    # "2025-01-20" → anno=2025, mese=1, giorno=20
    anno, mese, giorno = data_futura.split("-")
    data_target = datetime.date(int(anno), int(mese), int(giorno))

    # Calcola differenza
    differenza = data_target - oggi  # Ritorna oggetto timedelta

    return differenza.days  # Estrai numero giorni


def e_weekend():
    """
    Controlla se oggi è sabato o domenica

    Ritorna:
    - True se weekend
    - False se giorno feriale

    Esempio:
    >>> e_weekend()  # Se oggi è sabato
    True
    """
    oggi = datetime.date.today()
    giorno_settimana = oggi.weekday()  # 0=Lun, 1=Mar, ..., 5=Sab, 6=Dom

    # Sabato=5, Domenica=6
    return giorno_settimana >= 5


# TEST del modulo
if __name__ == "__main__":
    print("=== TEST DATE UTILS ===\n")

    # Test 1: data_oggi
    print(f"data_oggi()")
    print(f"→ {data_oggi()}")
    print()

    # Test 2: giorni_a
    test_date = [
        "2025-01-15",  # Futuro vicino
        "2025-02-14",  # San Valentino
        "2025-12-25",  # Natale
    ]
    print("giorni_a(data_futura):")
    for data in test_date:
        giorni = giorni_a(data)
        print(f"  {data} → tra {giorni} giorni")
    print()

    # Test 3: e_weekend
    print(f"e_weekend()")
    print(f"→ {e_weekend()}")
    if e_weekend():
        print("  🎉 È weekend!")
    else:
        print("  💼 Giorno feriale")
