# "os" dá acesso às variáveis de ambiente do programa. Usamos os.getenv() lá embaixo
# para ler a chave do OpenRouter que o load_dotenv() carregou do .env.
import os

from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

load_dotenv()

# init_chat_model cria o modelo a partir do nome + provider, sem importar a classe específica.
# "gemini-flash-lite-latest" aponta sempre para o Gemini flash-lite mais novo (barato e com uso gratuito).
gemini = init_chat_model(model="gemini-flash-lite-latest", model_provider="google_genai")
answer_gemini = gemini.invoke("Hello World")

# .text devolve só o texto da resposta (sem metadados).
print(answer_gemini.text)

# Cada provider procura sozinho uma variável com nome fixo:
#   google_genai -> GOOGLE_API_KEY  (por isso o Gemini acima não precisou de api_key)
#   openai       -> OPENAI_API_KEY
# Aqui usamos o provider "openai", mas passando pelo OpenRouter. Se não informarmos nada,
# ele pegaria a OPENAI_API_KEY (a chave da OpenAI). Por isso lemos a chave do OpenRouter
# com os.getenv() e entregamos explicitamente em api_key.
gpt = init_chat_model(
    model="openai/gpt-oss-20b",
    model_provider="openai",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

answer_gpt = gpt.invoke("Hello World")
print("GPT: ",answer_gpt.text)