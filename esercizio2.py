import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv('.env')

client = OpenAI()

# System prompt per estrarre i dati in formato chiave-valore
system_prompt = """Sei un assistente specializzato nell'estrazione di informazioni.
Analizza il testo fornito dall'utente ed estrai i seguenti dati sulla persona descritta, presentandoli esattamente in questo formato chiave-valore:

Nome: [nome estratto]
Cognome: [cognome estratto]
Età: [età estratta]
Professione: [professione estratta]

Regole:
- Se un'informazione non è presente nel testo, scrivi "Non specificato".
- Non inventare alcun dato.
- Restituisci esclusivamente le tre righe richieste, senza aggiungere saluti, introduzioni o commenti."""

input_text = input("Inserisci la descrizione della persona: ")

completion = client.chat.completions.create(
    model="gpt-4.1-mini",
    temperature=0.0,  # Massima precisione, nessuna creatività
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": input_text}
    ],
)

print("\nDati estratti:")
print(completion.choices[0].message.content)