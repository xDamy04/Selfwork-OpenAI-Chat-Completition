import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv('.env')

client = OpenAI()

# System prompt per generare domande di comprensione basate solo sul testo
system_prompt = """Sei un insegnante esperto nella creazione di esercizi di comprensione del testo.
Leggi attentamente il brano fornito dall'utente e genera 3 domande di comprensione chiare e mirate.

Regole da seguire:
1. Basati esclusivamente sulle informazioni esplicitamente presenti nel testo. Non fare domande che richiedano conoscenze esterne.
2. Varia il tipo di domande (es. dettagli specifici, causa-effetto, idea principale) per verificare una reale comprensione.
3. Restituisci esclusivamente l'elenco numerato delle domande, senza aggiungere introduzioni, risposte o commenti."""

input_text = input("Incolla il breve testo su cui generare le domande: ")

completion = client.chat.completions.create(
    model="gpt-4.1-mini",
    temperature=0.4,  # Equilibrio tra aderenza al testo e varietà nella formulazione
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": input_text}
    ],
)

print("\nDomande di comprensione:")
print(completion.choices[0].message.content)
