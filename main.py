def avaliar_mensagem(texto: str) -> str:
    quantidade_palavras = len(texto.split())

    if quantidade_palavras <= 20:
        return 'simples'
    else:
        return 'complexa'

def escolher_modelo(complexidade: str):
    if complexidade == 'simples':
        return 'Escolher modelo barato'
    
    return 'Escolher modelo de fronteira'

def chamar_modelo(modelo, prompt):
    pass


prompt = input("Você: ").strip()

if not prompt:
    print("A mensagem não pode ser vazia.")
else:
    complexidade = avaliar_mensagem(prompt)
    modelo = escolher_modelo(complexidade)
    # print("Chamar API do modelo.")
    # print("Retornar resposta.")

    print(complexidade)
    print(modelo)
