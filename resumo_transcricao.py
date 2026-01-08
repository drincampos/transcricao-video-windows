import os
from openai import OpenAI
from dotenv import load_dotenv

# Carregar variáveis de ambiente do arquivo .env
load_dotenv()

# Utiliza o modelo da Deepseek
DEEP_SEEK_API_KEY="sk-21cd89df71df453984112cee2ed8cd71"
client = OpenAI(api_key=DEEP_SEEK_API_KEY, base_url="https://api.deepseek.com")

# Configurar a chave da API da OpenAI
# OpenAI.api_key = os.getenv('OPENAI_API_KEY')

def gerar_resumo(texto):
    messages = [
        {"role": "system", "content": "Você é um assistente que resume conversas."},
        {"role": "user", "content": (
            "Analisando o texto abaixo crie um resumo da conversa, "
            "liste as decisões tomadas e liste eventuais tarefas, prazos e responsáveis pela sua execução:\n\n"
            f"{texto}"
        )}
    ]
    
    response = client.chat.completions.create(
        model="deepseek-reasoner",  # modelo de raciocínio da Deepseek
        messages=messages,
        temperature=0.1,
        stream=False
    )
    
    resumo = response.choices[0].message.content
    return resumo