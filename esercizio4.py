import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv('.env')

client = OpenAI()

data = {
    "name": input("Inserisci il nome: "),
    "age": input("Inserisci l'età: "),
    "city": input("Inserisci la città: "),
    "profession": input("Inserisci la professione: ")
}

system_prompt = """Sei un assistente esperto nella scrittura di testi chiari e naturali.
Riceverai un dizionario di dati su una persona. Trasforma queste informazioni in una breve descrizione testuale completa e scorrevole in italiano.

Regole:
1. Integra tutti i dati forniti in modo naturale, evitando elenchi puntati.
2. Non inventare dettagli o caratteristiche non presenti nei dati.
3. Restituisci esclusivamente la descrizione finale, senza titoli, saluti o commenti."""

completion = client.chat.completions.create(
    model="gpt-4.1-mini",
    temperature=0.4,
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": str(data)}  # Basta str(data) per trasformarlo in testo
    ],
)

print("Descrizione generata:")
print(completion.choices[0].message.content)
