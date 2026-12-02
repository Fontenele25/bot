import streamlit as st
import random
import string
import unicodedata
from duckduckgo_search import DDGS

# Configuração da página
st.set_page_config(page_title="EduBot - Assistente Escolar", page_icon="🎓")

# Base de conhecimento original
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

def preparar_texto(frase):
    frase = frase.lower()
    frase_sem_acento = ''.join(
        c for c in unicodedata.normalize('NFD', frase)
        if unicodedata.category(c) != 'Mn'
    )
    frase_limpa = frase_sem_acento.translate(str.maketrans('', '', string.punctuation))
    return frase_limpa.split()

def escolher_resposta(palavras_usuario):
    melhor_assunto = None
    maior_acertos = 0
    for assunto, dados in base_conhecimento.items():
        acertos = sum(1 for palavra in palavras_usuario if palavra in dados["palavras_chave"])
        if acertos > maior_acertos:
            maior_acertos = acertos
            melhor_assunto = assunto

    if melhor_assunto is not None:
        return base_conhecimento[melhor_assunto]["resposta"], True
    else:
        return None, False

def pesquisar_na_internet(pergunta):
    """Realiza busca no DuckDuckGo quando a base local não tem resposta."""
    try:
        # Adiciona contexto educacional/brasileiro e limita a 3 resultados
        resultados = DDGS().text(pergunta, region='br-pt', max_results=3)
        
        if not resultados:
            return "Não encontrei informações sobre isso na base da escola nem na internet. Tente reformular sua pergunta!"
        
        resposta_web = "🌐 *Não encontrei isso nas regras da escola, mas pesquisei na internet para você:*\n\n"
        for res in resultados:
            titulo = res.get('title', 'Sem título')
            resumo = res.get('body', '')
            link = res.get('href', '')
            resposta_web += f"**{titulo}**\n{resumo}\n🔗 [Acessar fonte]({link})\n\n"
            
        return resposta_web
    except Exception as e:
        return f"Desculpe, não encontrei na base da escola e houve uma falha ao conectar à internet ({e})."

# --- INTERFACE VISUAL (STREAMLIT) ---
st.title("🎓 EduBot - Assistente Escolar")

# Barra lateral com os tópicos disponíveis
with st.sidebar:
    st.header("Assuntos da Escola")
    st.markdown("""
    - ⏰ Horários e Turnos
    - 📚 Biblioteca
    - 🎉 Eventos e Passeios
    - 🍎 Merenda e Intervalo
    - 📄 Secretaria
    - 👕 Uniforme
    - 📝 Provas e Notas
    - ⚽ Esportes e Quadra
    - 💻 Laboratório e Wi-Fi
    - 🚌 Transporte Escolar
    - 🏫 Coordenação e Diretoria
    - 🎒 Achados e Perdidos
    """)
    st.divider()
    st.info("💡 **Dica:** Se você perguntar algo fora dessa lista (ex: dúvidas de matérias ou curiosidades), eu pesquiso na internet!")
    
    if st.button("Limpar Conversa"):
        st.session_state.mensagens = []
        st.rerun()

# Inicializa o histórico de mensagens na sessão
if "mensagens" not in st.session_state:
    saudacoes = [
        "Olá! Eu sou o EduBot, o assistente virtual da escola. Como posso ajudar?",
        "Oi! Tudo bem? Sou um programa criado para tirar suas dúvidas sobre a escola ou pesquisar assuntos de estudo.",
        "Bem-vindo(a)! Sou o chatbot escolar e estou aqui para ajudar."
    ]
    st.session_state.mensagens = [{"role": "assistant", "content": random.choice(saudacoes)}]

# Exibe as mensagens anteriores na tela
for msg in st.session_state.mensagens:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Campo de entrada de texto na parte inferior da tela
if pergunta := st.chat_input("Digite sua dúvida sobre a escola ou algum tema de estudo..."):
    # Mostra a pergunta do usuário
    st.session_state.mensagens.append({"role": "user", "content": pergunta})
    with st.chat_message("user"):
        st.markdown(pergunta)

    # Processa a resposta
    palavras = preparar_texto(pergunta)
    resposta, encontrou_na_base = escolher_resposta(palavras)

    # Se não encontrou na base local, aciona a busca na web com indicador de carregamento
    if not encontrou_na_base:
        with st.spinner("Buscando informações na internet..."):
            resposta = pesquisar_na_internet(pergunta)

    # Mostra e salva a resposta do EduBot
    st.session_state.mensagens.append({"role": "assistant", "content": resposta})
    with st.chat_message("assistant"):
        st.markdown(resposta)
