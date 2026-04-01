import os
from dotenv import load_dotenv
from vector_store import VectorStore
from chatbot import Chatbot

# carregar .env
load_dotenv()

def main():
    print("🔄 Carregando base de conhecimento...")

    store = VectorStore()
    store.load_from_file("../inputs/sentencas.txt")

    bot = Chatbot(store)

    print("✅ Chatbot pronto!")
    print("Digite 'sair' para encerrar.\n")

    while True:
        question = input("Você: ")

        if question.lower() == "sair":
            print("Encerrando...")
            break

        answer = bot.ask(question)

        print(f"\n🤖 Bot: {answer}\n")


if __name__ == "__main__":
    main()