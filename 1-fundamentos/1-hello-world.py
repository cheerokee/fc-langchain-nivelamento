import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

# Usamos o OpenRouter no lugar da API da OpenAI: ele fala o mesmo "idioma" da OpenAI,
# então o ChatOpenAI funciona igual, só mudando o endereço, a chave e o nome do modelo.
# gpt-6-luna é o sucessor atual do modelo pequeno/barato usado no curso (gpt-5-nano).
model = ChatOpenAI(
    model="gpt-oss-20b",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    temperature=0.5,
)
message = model.invoke("Hello World")

print(message.content)
