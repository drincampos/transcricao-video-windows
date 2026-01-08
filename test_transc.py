import os
from openai import OpenAI
import subprocess
import math
from dotenv import load_dotenv
from datetime import datetime
import shutil

# Carregar variáveis de ambiente do arquivo .env
load_dotenv()

# Cliente OpenAI
client = OpenAI()

# Configurar a chave da API da OpenAI
OpenAI.api_key = os.getenv('OPENAI_API_KEY')

file = 'temp_audio/pedaco_0.mp3'
tr = ''

with open(file, 'rb') as f:
    audio_data = f.read()
    print(f.name)
    # response = openai.Audio.transcribe(audio_data)
    transcription = client.audio.transcriptions.create(
        model="whisper-1",
        file=f,
        language="pt"                
    )
    tr = transcription.text

with open("transcricao.txt", "w", encoding="utf-8") as arq:
    arq.write(tr)
