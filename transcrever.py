import os
from openai import OpenAI
import subprocess
import math
from dotenv import load_dotenv
from datetime import datetime
import shutil

# Carregar variáveis de ambiente do arquivo .env
load_dotenv()

# Configurar a chave da API da OpenAI

client = OpenAI(api_key="api_key")
# OpenAI.api_key = OPENAI_API_KEY

# Cliente OpenAI


def dividir_audio(arquivo_audio, pasta_temp, tamanho_max_mb=24):
    # Verifica se a pasta temporária existe
    if os.path.exists(pasta_temp):
        # Elimina a pasta temporária existente
        shutil.rmtree(pasta_temp)
    # Cria a pasta temporária
    os.makedirs(pasta_temp)

    # Obtém a duração do arquivo de áudio
    result = subprocess.run(['ffmpeg', '-i', arquivo_audio, '-hide_banner'], stderr=subprocess.PIPE, text=True)
    duration_line = [x for x in result.stderr.split('\n') if 'Duration' in x][0]
    duration = duration_line.split(',')[0].split('Duration:')[1].strip()
    hours, minutes, seconds = map(float, duration.split(':'))
    total_seconds = int(hours * 3600 + minutes * 60 + seconds)

    # Calcula o tamanho máximo em segundos para cada pedaço
    tamanho_max_segundos = tamanho_max_mb * 1024 * 1024 / (16 * 1024)  # Aproximadamente 1MB por minuto

    # Divide o áudio em pedaços
    num_pedacos = math.ceil(total_seconds / tamanho_max_segundos)
    for i in range(num_pedacos):
        inicio = i * tamanho_max_segundos
        fim = min((i + 1) * tamanho_max_segundos, total_seconds)
        arquivo_pedaco = os.path.join(pasta_temp, f'pedaco_{i}.mp3')
        subprocess.run(['ffmpeg', '-i', arquivo_audio, '-ss', str(inicio), '-to', str(fim), '-c', 'copy', arquivo_pedaco])

    return [os.path.join(pasta_temp, f'pedaco_{i}.mp3') for i in range(num_pedacos)]

def transcrever_audio(arquivo_audio, pasta_temp='temp_audio', limite_pedacos=None):

    # Divide o áudio em pedaços
    arquivos_pedacos = dividir_audio(arquivo_audio, pasta_temp)

    # Limita a quantidade de pedaços enviados para testes
    if limite_pedacos:
        arquivos_pedacos = arquivos_pedacos[:limite_pedacos]

    texto_completo = ""
    for arquivo_pedaco in arquivos_pedacos:
        with open(arquivo_pedaco, 'rb') as f:
            #audio_data = f.read()
            transcription = client.audio.transcriptions.create(
                model="whisper-1",
                file=f,
                language="pt"
            )
            texto_completo += transcription.text + " "

    return texto_completo

