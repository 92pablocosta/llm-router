import os
import requests
from dotenv import load_dotenv
import json

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")
URL = "https://openrouter.ai/api/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

prompt = 'Responda apenas "Funcionando"'

def requisicao_openrouter(modelo:str, prompt: str) -> requests.Response:
    payload = {
        "model": modelo,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ]
    }

    resposta = requests.post(
        url=URL,
        headers=headers,
        json=payload,
        timeout=60
    )

    resposta.raise_for_status()
    
    return resposta

resposta = requisicao_openrouter("openrouter/free", prompt)
dados = resposta.json()

with open("resposta.json", "w", encoding="utf-8") as arquivo:
    json.dump(dados, arquivo, indent=4, ensure_ascii=False)

print(f"STATUS: {resposta.status_code}")
print(f"MODELO: {dados["model"]}")
print(f'PROMPT: {prompt}')
print(f"RESPOSTA: {dados["choices"][0]["message"]["content"]}")
