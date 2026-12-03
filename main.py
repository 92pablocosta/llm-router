import os
import requests
from dotenv import load_dotenv


load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

URL = "https://openrouter.ai/api/v1/chat/completions"


def avaliar_mensagem(texto: str) -> str:
    quantidade_palavras = len(texto.split())

    if quantidade_palavras <= 20:
        return 'simples'
    else:
        return 'complexa'

def escolher_modelo(complexidade: str):
    if complexidade == 'simples':
        return 'modelo_economico'
    
    return 'modelo_avancado'

def chamar_modelo(modelo: str, prompt: str) -> str:
    pass


# prompt = input("Você: ").strip()

# if not prompt:
#     print("A mensagem não pode ser vazia.")
# else:
#     complexidade = avaliar_mensagem(prompt)
#     modelo = escolher_modelo(complexidade)
#     # print("Chamar API do modelo.")
#     # print("Retornar resposta.")

