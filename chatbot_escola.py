import random
import string
import unicodedata

# Base de conhecimento com 6 assuntos sobre a escola (Passo 2)
# Dica: As palavras-chave devem estar em minúsculas e sem acentos!
base_conhecimento = {
    "horarios": {
        "palavras_chave": ["horario", "hora", "entrada", "saida", "aula", "turno"],
        "resposta": "As aulas da manhã ocorrem das 07h00 às 12h00, e as da tarde das 13h00 às 18h00."
    },
    "biblioteca": {
        "palavras_chave": ["biblioteca", "livro", "emprestimo", "ler", "estudar", "devolucao"],
        "resposta": "A biblioteca funciona de segunda a sexta, das 08h00 às 17h00. Você pode pegar até 2 livros por 7 dias."
    },
    "eventos": {
        "palavras_chave": ["evento", "feira", "festa", "passeio", "calendario", "gincana"],
        "resposta": "Nosso próximo evento é a Feira de Ciências no dia 15 do próximo mês! Fique de olho nos murais."
    },
    "merenda": {
        "palavras_chave": ["merenda", "lanche", "comida", "cantina", "refeitorio", "almoco"],
        "resposta": "A merenda é servida no intervalo: às 09h30 pela manhã e às 15h30 à tarde."
    },
    "secretaria": {
        "palavras_chave": ["secretaria", "documento", "boletim", "declaracao", "matricula", "atestado"],
        "resposta": "A secretaria atende presencialmente das 07h30 às 16h30. Não envie dados pessoais por aqui!"
    },
    "uniforme": {
        "palavras_chave": ["uniforme", "roupa", "camiseta", "calca", "tenis", "vestimenta"],
        "resposta": "O uso da camiseta oficial da escola e calça jeans ou de moletom é obrigatório todos os dias."
    }
}

# Passo 3: Preparar o texto (minúsculas, sem acentos, sem pontuação e separado em palavras)
def preparar_texto(frase):
    # Deixa em minúsculas
    frase = frase.lower()
    
    # Remove acentos usando unicodedata
    frase_sem_acento = ''.join(
        c for c in unicodedata.normalize('NFD', frase)
        if unicodedata.category(c) != 'Mn'
    )
    
    # Remove pontuação usando string.punctuation
    frase_limpa = frase_sem_acento.translate(str.maketrans('', '', string.punctuation))
    
    # Separa a frase em uma lista de palavras
    palavras = frase_limpa.split()
    return palavras

# Passo 4: Comparar palavras e escolher a melhor resposta
def escolher_resposta(palavras_usuario):
    melhor_assunto = None
    maior_acertos = 0

    for assunto, dados in base_conhecimento.items():
        acertos = 0
        for palavra in palavras_usuario:
            if palavra in dados["palavras_chave"]:
                acertos += 1
        
        # Verifica se este assunto teve mais acertos que os anteriores
        if acertos > maior_acertos:
            maior_acertos = acertos
            melhor_assunto = assunto

    # Se encontrou algum acerto, retorna a resposta; senão, avisa que não sabe
    if melhor_assunto is not None:
        return base_conhecimento[melhor_assunto]["resposta"], True
    else:
        return "Desculpe, ainda não sei responder sobre isso. Tente perguntar sobre: horários, biblioteca, eventos, merenda, secretaria ou uniforme.", False

# Função principal para rodar o chatbot (Passos 1 e 5 + Desafios Extras)
def iniciar_chatbot():
    saudacoes = [
        "Olá! Eu sou o EduBot, o assistente virtual da escola.",
        "Oi! Tudo bem? Sou um programa criado para tirar suas dúvidas sobre a escola.",
        "Bem-vindo(a)! Sou o chatbot escolar e estou aqui para ajudar."
    ]
    
    perguntas_nao_entendidas = []

    # Passo 1: Apresentação e instrução de saída
    print("=" * 55)
    print(random.choice(saudacoes))
    print("Assuntos que eu domino: Horários, Biblioteca, Eventos, Merenda, Secretaria e Uniforme.")
    print("Para encerrar nossa conversa a qualquer momento, digite: sair")
    print("=" * 55)

    # Passo 5: Manter a conversa em loop
    while True:
        pergunta = input("\nVocê: ")
        
        # Prepara o texto digitado
        palavras = preparar_texto(pergunta)

        # Verifica se o usuário digitou apenas 'sair'
        if "sair" in palavras and len(palavras) == 1:
            print("\nEduBot: Foi um prazer ajudar! Até logo e bons estudos!")
            break

        # Busca a resposta
        resposta, entendeu = escolher_resposta(palavras)
        print(f"EduBot: {resposta}")

        # Guarda perguntas não entendidas (Desafio Extra)
        if not entendeu and pergunta.strip() != "":
            perguntas_nao_entendidas.append(pergunta)

    # Mostra o relatório final de perguntas não entendidas (Desafio Extra)
    if perguntas_nao_entendidas:
        print("\n--- Registro de perguntas que ainda preciso aprender ---")
        for p in perguntas_nao_entendidas:
            print(f"- {p}")

# Executa o programa
if __name__ == "__main__":
    iniciar_chatbot()