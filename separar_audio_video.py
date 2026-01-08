# VERSAO 2 DO CLOUD

import subprocess

def separar_audio_video(arquivo_entrada):
    '''
    # Extrair o áudio (sem vídeo) em formato WAV
    arquivo_saida_wav = arquivo_entrada + '.wav'
    subprocess.call(['ffmpeg', '-i', arquivo_entrada, '-vn', '-acodec', 'pcm_s16le', '-y', arquivo_saida_wav])
    '''
    
    # Extrair o áudio (sem vídeo) em formato MP3 (comentado)
    arquivo_saida = arquivo_entrada + '.mp3'
    subprocess.call(['ffmpeg', '-i', arquivo_entrada, '-vn', '-acodec', 'libmp3lame', '-y', arquivo_saida])
    
    # Retorna o nome completo do arquivo
    return arquivo_saida