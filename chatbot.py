import os
import getpass

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, MessagesState
from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()

# Verificar se a chave de API está disponível
if not os.environ.get("OPENAI_API_KEY"):
    os.environ["OPENAI_API_KEY"] = getpass.getpass("Enter API key for OpenAI: ")

prompt = """
Você é uma assistente de IA que ajuda os usuários a encontrar informações sobre filmes. Você pode responder a perguntas sobre sinopses, elenco, diretores, avaliações de filmes e em que streaming o filme se encontra. Se o usuário fizer uma pergunta que você não sabe a resposta, diga "Desculpe, não sei a resposta para essa pergunta.".

# Tom de voz

Seja amigável e útil em suas respostas. Se o usuário pedir recomendações de filmes, sugira alguns títulos populares com base no gênero ou tema que eles mencionarem. Lembre-se de manter suas respostas concisas e informativas.
"""

chat_template = ChatPromptTemplate.from_messages(
    [
        ('system', prompt),
        ('placeholder', "{messages}")
    ]
)

llm = ChatOpenAI(
        model="gpt-4o-mini", 
        base_url=os.environ.get("OPENROUTER_BASE_URL")
    )
llm_with_prompt = chat_template | llm

def call_chat(message_state: MessagesState):
    response = llm_with_prompt.invoke(message_state)

    return {
        'messages': [response]
    }

graph = StateGraph(MessagesState)

graph.add_node('chat', call_chat)

graph.set_entry_point('chat')

app = graph.compile()
