import tkinter as tk
from tkinter import filedialog
from separar_audio_video import separar_audio_video
from transcrever import transcrever_audio
from resumo_transcricao import gerar_resumo

# Variável global para armazenar o nome do arquivo
arquivo_selecionado = None
arquivo_audio = None

def selecionar_video():
    global arquivo_selecionado
    # Abre a janela de seleção de arquivos e permite apenas arquivos .mp4
    arquivo = filedialog.askopenfilename(filetypes=[("Arquivos MP4", "*.mp4")])
    if arquivo:
        # Atualiza a variável global e o label com o nome do arquivo
        arquivo_selecionado = arquivo
        label_arquivo.config(text=f"Arquivo selecionado: {arquivo}")

def processar_video():
    global arquivo_audio
    if arquivo_selecionado:
        # Atualiza o status para "Processando..."
        label_status.config(text="Processando...", fg="blue")
        janela.update_idletasks()  # Atualiza a interface gráfica

        # Chama a função para processar o vídeo e captura o nome do arquivo MP3 gerado
        arquivo_audio = separar_audio_video(arquivo_selecionado)

        # Atualiza o status para "Processamento concluído" e exibe o nome do arquivo MP3 gerado
        label_status.config(text=f"Processamento concluído: {arquivo_audio}", fg="green")

def transcrever_audio_func():
    if arquivo_audio:
        # Atualiza o status para "Transcrevendo..."
        label_transcricao.config(text="Transcrevendo...", fg="blue")
        janela.update_idletasks()  # Atualiza a interface gráfica

        # Chama a função para transcrever o áudio
        texto_transcrito = transcrever_audio(arquivo_audio, pasta_temp='temp_audio', limite_pedacos=10)

        label_transcricao.config(text=f"Transcrição concluída! Salvando arquivo de texto!", fg="green")

        # Salva a transcrição em um arquivo .txt
        with open(arquivo_selecionado + "_Transc.txt", 'w', encoding='utf-8') as f:
            f.write(texto_transcrito)

        label_transcricao.config(text=f"Arquivo de texto salvo. Iniciando resumo!", fg="green")

        resumo = gerar_resumo(texto_transcrito)

        with open(f"{arquivo_selecionado}_Resumo.md", "w", encoding="utf-8") as resumo_video:
            resumo_video.write(resumo)

        label_transcricao.config(text=f"Resumo salvo no arquivo '{arquivo_selecionado}_Resumo.md'", fg="green")

# Cria a janela principal
janela = tk.Tk()
janela.title("Selecionar Vídeo")

# Cria o botão "Selecionar vídeo"
botao_selecionar = tk.Button(janela, text="Selecionar vídeo", command=selecionar_video)
botao_selecionar.pack(pady=20)

# Cria um label para exibir o nome do arquivo selecionado
label_arquivo = tk.Label(janela, text="Nenhum arquivo selecionado")
label_arquivo.pack(pady=20)

# Cria o botão "Processar vídeo"
botao_processar = tk.Button(janela, text="Processar vídeo", command=processar_video)
botao_processar.pack(pady=20)

# Cria um label para exibir o status do processamento
label_status = tk.Label(janela, text="")
label_status.pack(pady=20)

# Cria o botão "Transcrever áudio"
botao_transcrever = tk.Button(janela, text="Transcrever áudio", command=transcrever_audio_func)
botao_transcrever.pack(pady=20)

# Cria um label para exibir o status da transcrição
label_transcricao = tk.Label(janela, text="")
label_transcricao.pack(pady=20)

# Inicia o loop principal da interface gráfica
janela.mainloop()
