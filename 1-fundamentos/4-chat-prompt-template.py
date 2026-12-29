# Aula: ChatPromptTemplate
#
# Na aula anterior, o PromptTemplate gerava UM texto só.
# Modelos de chat, porém, recebem uma LISTA de mensagens, cada uma com um papel:
#   - system: instruções de comportamento ("quem" o modelo deve ser, como responder);
#   - user:   o que a pessoa pergunta;
#   - (ai:    as respostas do modelo, usadas quando montamos um histórico de conversa).
# O ChatPromptTemplate é o "molde" dessa lista, com variáveis entre {} para preencher depois.

# "os" dá acesso às variáveis de ambiente; usamos os.getenv() para ler a chave do OpenRouter.
import os

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

# Carrega o .env (chaves de API) para as variáveis de ambiente do programa.
load_dotenv()

# 1) DEFINIR AS MENSAGENS DO MOLDE
# Cada mensagem é uma tupla (papel, texto). O texto pode ter variáveis entre {}.
# {style} e {question} ainda não têm valor: serão preenchidas no passo 3.
system = ("system", "you are an assistant that answers questions in a {style} style")
user = ("user", "{question}")

# 2) CRIAR O TEMPLATE
# A ordem da lista é a ordem em que o modelo lê: primeiro as instruções, depois a pergunta.
# O LangChain descobre sozinho as variáveis ({style} e {question}) lendo os textos.
chat_prompt = ChatPromptTemplate([system,user])

# 3) PREENCHER AS VARIÁVEIS
# format_messages() troca cada {variável} pelo valor informado e devolve uma lista de
# objetos de mensagem (SystemMessage, HumanMessage...), prontos para enviar ao modelo.
# O mesmo template serve para outros estilos e perguntas: é só mudar os valores aqui.
messages = chat_prompt.format_messages(style="funny", question="Who is Alan Turing?")

# Mostra o que de fato vai para o modelo. Repare que o papel "user" aparece como "human":
# é o nome interno que o LangChain usa para mensagens da pessoa (HumanMessage).
for msg in messages:
    print(f"{msg.type}: {msg.content}")

# 4) CRIAR O MODELO
# Usamos o ChatOpenAI apontando para o OpenRouter, que aceita o mesmo formato da API da OpenAI.
model = ChatOpenAI(
    model="gpt-oss-20b",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    # temperature controla a criatividade: 0 = respostas mais previsíveis,
    # valores maiores = mais variadas (e mais chance de "viajar").
    temperature=0.5,
)

# 5) ENVIAR AS MENSAGENS
# invoke() aceita a lista de mensagens inteira: o modelo lê o system e responde ao user.
result = model.invoke(messages)

# result é um AIMessage (a mensagem de resposta do modelo); .content traz o texto.
print(result.content)
