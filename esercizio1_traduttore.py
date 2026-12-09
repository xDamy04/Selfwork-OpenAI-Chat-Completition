# TODO Inizializza il client di Open AI
import os, openai
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv('.env')
openai.api_key = os.environ['OPENAI_API_KEY']
client = OpenAI()

# Definizione del prompt di sistema per la traduzione bidirezionale
system_prompt = """Sei un traduttore professionista madrelingua italiano e inglese.
Rileva automaticamente la lingua del testo fornito e traducilo nell'altra lingua (dall'italiano all'inglese o dall'inglese all'italiano).
Mantieni il tono, il registro e il significato originale, garantendo una resa naturale e fluida.
Restituisci esclusivamente il testo tradotto, senza commenti o spiegazioni."""

input_text = input("Inserisci il testo da tradurre (IT o EN): ")

completion = client.chat.completions.create(
    model="gpt-4.1-mini",
    temperature=0.3,
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": input_text}
    ],
)

print("\nTraduzione:")
print(completion.choices[0].message.content)