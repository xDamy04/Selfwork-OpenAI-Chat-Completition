import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv('.env')

client = OpenAI()

# System prompt ottimizzato per la sintesi estrema
system_prompt = """Sei un giornalista esperto nella sintesi di notizie.
Riassumi l'articolo fornito dall'utente in un unico paragrafo chiaro, oggettivo e informativo, cogliendo solo i punti essenziali.

Regole ferree:
1. Lunghezza massima tassativa: 255 caratteri (spazi inclusi). Per sicurezza, mantieniti intorno ai 220-230 caratteri.
2. Scrivi un solo paragrafo continuo, senza andare a capo e senza elenchi puntati.
3. Restituisci esclusivamente il riassunto, senza titoli, introduzioni o commenti."""

input_text = input("Incolla il testo dell'articolo da riassumere: ")

completion = client.chat.completions.create(
    model="gpt-4.1-mini",
    temperature=0.3, # Bassa temperatura per restare fedeli ai fatti dell'articolo
    max_tokens=100,  # Limite di sicurezza extra per evitare risposte troppo lunghe
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": input_text}
    ],
)

riassunto = completion.choices[0].message.content.strip()

print("\nRiassunto:")
print(riassunto)
print(f"\nLunghezza: {len(riassunto)} / 255 caratteri")