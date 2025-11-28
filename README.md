# 🧰 Utils Toolkit

Libreria personale di funzioni riusabili per progetti AI Product Builder.

**Creato:** Giorno 11 del percorso
**Scopo:** Toolkit riusabile per prossimi 80 giorni

---

## 📦 Moduli

### 📝 `text_utils.py`

Funzioni per elaborazione testo:

- `pulisci_testo(testo)` - Normalizza testo (lowercase, spazi)
- `conta_parole(testo)` - Conta frequenza parole
- `estrai_hashtags(testo)` - Estrae hashtags da testo

### 🔢 `number_utils.py`

Funzioni per operazioni numeriche:

- `is_primo(n)` - Verifica se numero è primo
- `statistiche(numeri)` - Calcola media, min, max, somma
- `genera_random(quanti, min, max)` - Lista numeri casuali

### 📅 `date_utils.py`

Funzioni per date e orari:

- `data_oggi()` - Data formattata "11 Gennaio 2025, Sabato"
- `giorni_a(data_futura)` - Giorni mancanti a data
- `e_weekend()` - True se sabato/domenica

### 🎮 `main.py`

Menu interattivo demo per testare tutte le funzioni.

---

## 🚀 Uso

```python
# Importa moduli
import text_utils
import number_utils
import date_utils

# Usa funzioni
testo_pulito = text_utils.pulisci_testo("  CIAO mondo  ")
print(testo_pulito)  # → "ciao mondo"

oggi = date_utils.data_oggi()
print(oggi)  # → "11 Gennaio 2025, Sabato"
```

## 🎯 Dove userò

- ✅ Bot Telegram (pulizia input user)
- ✅ Analisi social media (hashtags, frequenze)
- ✅ Automazioni con date (reminder, scheduling)
- ✅ Validazione dati (numeri primi, statistiche)

## 📚 Tech Stack

- Python 3.11
- Standard library: `random`, `datetime`
- No dipendenze esterne

---

Parte del percorso: **90-Day AI Product Builder**

