import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def conversar_com_gpt():
    while True:
        user_input = input("Você: ")

        if user_input.lower() in ["sair", "exit", "quit", "tchau", "até mais"]:
            print("Encerrando a conversa. Até mais!")
            break

        completion = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": user_input
                },
            ],
            model="llama-3.3-70b-versatile"
        )
        
        reply = completion.choices[0].message.content
        print("Groq IA:", reply)
        # print(completion.usage)

if __name__ == "__main__":
    conversar_com_gpt()