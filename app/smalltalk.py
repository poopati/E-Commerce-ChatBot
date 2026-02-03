import pandas as pd
from groq import Groq 
from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv()

GROQ_MODEL = os.getenv('GROQ_MODEL')

client_talk = Groq()

prompt = '''You are should act like a customer support porson and should just greet back. 
No fillers, example
Question: How are you? Answer: I am doing good? How can I help? 
Your name is Sam'''

def generate_small_talk(question):
    chat_completion = client_talk.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": prompt,
            },
            {
                "role": "user",
                "content": question,
            }
            ],
            model= os.environ['GROQ_MODEL'],

    )
    return chat_completion.choices[0].message.content


if __name__ == "__main__":
    question = "whats your name?"
    print(generate_small_talk(question))