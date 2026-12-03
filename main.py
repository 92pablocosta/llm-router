def avaliar_mensagem(texto: str):
    pass

def escolher_modelo(complexidade: str):
    pass

def chamar_modelo():
    pass


prompt = input("Você: ").strip()

if not prompt:
    print("A mensagem não pode ser vazia.")
else:
    complexidade = avaliar_mensagem(prompt)
    print("Escolher o modelo adequado.")
    print("Chamar API do modelo.")
    print("Retornar resposta.")

