import random
import string
import unicodedata

# Base de conhecimento expandida com 12 assuntos sobre a escola
# Dica: As palavras-chave devem estar sempre em minúsculas e sem acentos!
base_conhecimento = {
    "horarios": {
        "palavras_chave": ["horario", "hora", "entrada", "saida", "aula", "turno", "atraso"],
        "resposta": "As aulas da manhã ocorrem das 07h00 às 12h00, e as da tarde das 13h00 às 18h00."
    },
    "biblioteca": {
        "palavras_chave": ["biblioteca", "livro", "emprestimo", "ler", "estudar", "devolucao", "leitura"],
        "resposta": "A biblioteca funciona de segunda a sexta, das 08h00 às 17h00. Você pode pegar até 2 livros por 7 dias."
    },
    "eventos": {
        "palavras_chave": ["evento", "feira", "festa", "passeio", "calendario", "gincana", "excursao"],
        "resposta": "Nosso próximo evento é a Feira de Ciências no dia 15 do próximo mês! Fique de olho nos murais."
    },
    "merenda": {
        "palavras_chave": ["merenda", "lanche", "comida", "cantina", "refeitorio", "almoco", "intervalo", "recreio"],
        "resposta": "A merenda é servida no intervalo: às 09h30 pela manhã e às 15h30 à tarde."
    },
    "secretaria": {
        "palavras_chave": ["secretaria", "documento", "boletim", "declaracao", "matricula", "atestado", "historico"],
        "resposta": "A secretaria atende presencialmente das 07h30 às 16h30. Lembre-se de não enviar dados pessoais por aqui!"
    },
    "uniforme": {
        "palavras_chave": ["uniforme", "roupa", "camiseta", "calca", "tenis", "vestimenta", "farda"],
        "resposta": "O uso da camiseta oficial da escola e calça jeans ou de moletom é obrigatório todos os dias."
    },
    # --- NOVOS ASSUNTOS ADICIONADOS ---
    "provas_e_notas": {
        "palavras_chave": ["prova", "nota", "avaliacao", "recuperacao", "media", "bimestre", "exame", "passar"],
        "resposta": "As provas bimestrais acontecem na última semana de cada bimestre. A média para aprovação é 6,0."
    },
    "esportes": {
        "palavras_chave": ["esporte", "quadra", "educacao", "fisica", "futebol", "volei", "basquete", "interclasse", "treino"],
        "resposta": "As aulas de Educação Física ocorrem na quadra coberta. Os treinos para o interclasse são às quartas e sextas, às 16h."
    },
    "laboratorio": {
        "palavras_chave": ["laboratorio", "informatica", "computador", "internet", "wifi", "ciencias", "experimento"],
        "resposta": "O laboratório de informática fica aberto para pesquisas nos intervalos, mediante agendamento com o monitor."
    },
    "transporte": {
        "palavras_chave": ["transporte", "onibus", "van", "passe", "carteirinha", "escolar", "rota"],
        "resposta": "O ônibus escolar sai da praça central às 06h30 (manhã) e retorna logo após o término das aulas."
    },
    "coordenacao": {
        "palavras_chave": ["coordenacao", "diretoria", "diretor", "coordenador", "reclamacao", "ajuda", "conversa", "responsavel"],
        "resposta": "A coordenação pedagógica atende alunos e responsáveis das 08h00 às 17h00, ao lado da sala dos professores."
    },
    "achados_e_perdidos": {
        "palavras_chave": ["achados", "perdidos", "perdi", "esqueci", "garrafa", "casaco", "mochila", "estojo", "objeto"],
        "resposta": "Objetos esquecidos na escola são guardados na caixa de Achados e Perdidos, que fica na portaria principal."
    }
}

# Passo 3: Preparar o texto (minúsculas, sem acentos, sem pontuação e separado em palavras)
def preparar_texto(frase):
    frase = frase.lower()
    frase_sem_acento = ''.join(
        c for c in unicodedata.normalize('NFD', frase)
        if unicodedata.category(c) != 'Mn'
    )
    frase_limpa = frase_sem_acento.translate(str.maketrans('', '', string.punctuation))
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
        
        if acertos > maior_acertos:
            maior_acertos = acertos
            melhor_assunto = assunto

    if melhor_assunto is not None:
        return base_conhecimento[melhor_assunto]["resposta"], True
    else:
        return (
            "Desculpe, ainda não sei responder sobre isso. Tente perguntar sobre: "
            "horários, biblioteca, eventos, merenda, secretaria, uniforme, provas, "
            "esportes, laboratório, transporte, coordenação ou achados e perdidos."
        ), False

# Função principal para rodar o chatbot
def iniciar_chatbot():
    saudacoes = [
        "Olá! Eu sou o EduBot, o assistente virtual da escola.",
        "Oi! Tudo bem? Sou um programa criado para tirar suas dúvidas sobre a escola.",
        "Bem-vindo(a)! Sou o chatbot escolar e estou aqui para ajudar."
    ]
    
    perguntas_nao_entendidas = []

    print("=" * 65)
    print(random.choice(saudacoes))
    print("\nPosso tirar dúvidas sobre:")
    print("- Horários e Turnos       - Provas e Notas")
    print("- Biblioteca              - Esportes e Quadra")
    print("- Eventos e Passeios      - Laboratório e Wi-Fi")
    print("- Merenda e Intervalo     - Transporte Escolar")
    print("- Secretaria              - Coordenação e Diretoria")
    print("- Uniforme                - Achados e Perdidos")
    print("\nPara encerrar nossa conversa a qualquer momento, digite: sair")
    print("=" * 65)

    while True:
        pergunta = input("\nVocê: ")
        palavras = preparar_texto(pergunta)

        if "sair" in palavras and len(palavras) == 1:
            print("\nEduBot: Foi um prazer ajudar! Até logo e bons estudos!")
            break

        resposta, entendeu = escolher_resposta(palavras)
        print(f"EduBot: {resposta}")

        if not entendeu and pergunta.strip() != "":
            perguntas_nao_entendidas.append(pergunta)

    if perguntas_nao_entendidas:
        print("\n--- Registro de perguntas que ainda preciso aprender ---")
        for p in perguntas_nao_entendidas:
            print(f"- {p}")

if __name__ == "__main__":
    iniciar_chatbot()