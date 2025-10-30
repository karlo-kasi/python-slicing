"""
🟢 LIVELLO BASE
Esercizio 1: Primi e Ultimi
Data la lista numeri = [10, 20, 30, 40, 50, 60, 70, 80, 90]:

Stampa i primi 3 elementi
Stampa gli ultimi 3 elementi
Stampa tutto tranne il primo e l'ultimo
"""

numeri = [10, 20, 30, 40, 50, 60, 70, 80, 90]

print(numeri[:3])
print(numeri[6:])
print(numeri[2:8])

"""
Esercizio 2: Metà Lista
Data la lista lettere = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']:

Stampa la prima metà
Stampa la seconda metà
"""

lettere = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']

print(lettere[:4])
print(lettere[4:])

"""
Esercizio 3: Palindromo
Chiedi all'utente una parola e verifica se è un palindromo usando lo slicing.

Esempi di palindromi: "anna", "radar", "osso"
"""

"""parola_utente = input("Inserisci una parola: ")

if parola_utente[::-1].lower() == parola_utente.lower():
    print(f"La parola {parola_utente} è Palindroma!")
else:
    print(f"La parola {parola_utente} NON è Palindroma!")    
"""
"""

🟡 LIVELLO INTERMEDIO
Esercizio 4: Elementi Alternati
Data la lista numeri = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]:

Stampa solo i numeri in posizione pari (indici 0, 2, 4, ...)
Stampa solo i numeri in posizione dispari (indici 1, 3, 5, ...)
"""
numeri = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print(numeri[1::2]) 
print(numeri[::2]) 

"""
Esercizio 5: Inverti Ogni Parola
Chiedi all'utente una frase e inverti ogni singola parola, ma mantieni l'ordine delle parole.

Input: "ciao come stai"
Output: "oaic emoc iats"
"""

"""
frase_utente = input("Inserisci una frase: ")
lista_parola = []
parole = frase_utente.split()
for parola in parole:
      lista_parola.append(parola[::-1])

print(" ".join(lista_parola))

#list comprehension in una sola riga (più "pythonico")
frase_utente = input("Inserisci una frase: ")
parole_invertite = [parola[::-1] for parola in frase_utente.split()]
print(" ".join(parole_invertite))
"""

"""
Esercizio 6: Primi e Ultimi N
Chiedi all'utente un numero N e una lista di numeri. Stampa:

I primi N elementi
Gli ultimi N elementi
Tutti tranne i primi N
Tutti tranne gli ultimi N
"""
N = int(input("Inserisci un numero N: "))
input_utente = (input("Inserisci i numeri separati da spazio: "))

lista = input_utente.split()

print(f"Primi {N} elementi: {lista[:N]}")
print(f"Ultimi {N} elementi: {lista[-N:]}")
print(f"Tutti tranne i primi {N}: {lista[N:]}")
print(f"Tutti tranne gli ultimi {N}: {lista[:-N]}")
"""

🔴 LIVELLO AVANZATO
Esercizio 7: Ruota Lista
Data una lista, ruotala di N posizioni a destra usando lo slicing.

Input: [1, 2, 3, 4, 5], N=2
Output: [4, 5, 1, 2, 3]

"""

lista = [1, 2, 3, 4, 5]
N = 2

lista_ruotata = lista[-N:] + lista[:-N]
print(lista_ruotata)

"""

Esercizio 8: Ogni Terzo al Contrario
Data una lista, prendi ogni terzo elemento partendo dalla fine.

Input: [10, 20, 30, 40, 50, 60, 70, 80, 90]
Output: [90, 60, 30]

Esercizio 9: Specchio
Data una lista, crea una nuova lista che contiene la lista originale + la lista invertita (senza duplicare l'elemento centrale).

Input: [1, 2, 3, 4, 5]
Output: [1, 2, 3, 4, 5, 4, 3, 2, 1]

Esercizio 10: Estrai Sottostringa
Chiedi all'utente una stringa e due numeri (inizio e fine). Estrai la sottostringa usando lo slicing, ma:

Se inizio è negativo, parti dalla fine
Se fine è negativo, conta dalla fine
Se inizio > fine, inverti la sottostringa
    """
