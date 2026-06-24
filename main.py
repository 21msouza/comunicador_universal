import customtkinter as ctk
import sounddevice as sd
from scipy.io.wavfile import write
import whisper
from deep_translator import GoogleTranslator
from gtts import gTTS
from langdetect import detect
import pygame
import threading
import os
import time

########################################################################
# CONFIGURAÇÕES
########################################################################

SAMPLE_RATE = 44100
DURATION = 8

os.makedirs("temp", exist_ok=True)
os.makedirs("output", exist_ok=True)

########################################################################
# CARREGAR WHISPER
########################################################################

print("Carregando modelo Whisper...")

model = whisper.load_model("base")

print("Modelo carregado.")

########################################################################
# ÁUDIO
########################################################################

def gravar_audio():

    arquivo = "temp/audio.wav"

    gravacao = sd.rec(
        int(DURATION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1
    )

    sd.wait()

    write(
        arquivo,
        SAMPLE_RATE,
        gravacao
    )

    return arquivo

########################################################################
# TRANSCRIÇÃO
########################################################################

def transcrever_audio(arquivo):

    resultado = model.transcribe(
        arquivo
    )

    return resultado["text"]

########################################################################
# TRADUÇÃO
########################################################################

def traduzir_texto(texto, destino):

    traducao = GoogleTranslator(
        source="auto",
        target=destino
    ).translate(texto)

    return traducao

########################################################################
# VOZ
########################################################################

def gerar_audio(texto, idioma):

    arquivo = "output/traducao.mp3"

    tts = gTTS(
        text=texto,
        lang=idioma
    )

    tts.save(arquivo)

    return arquivo

########################################################################
# REPRODUÇÃO
########################################################################

def reproduzir_audio(arquivo):

    pygame.mixer.init()

    pygame.mixer.music.load(arquivo)

    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        time.sleep(0.1)

########################################################################
# IDIOMAS
########################################################################

IDIOMAS = {
    "Português": "pt",
    "Inglês": "en",
    "Espanhol": "es",
    "Francês": "fr",
    "Italiano": "it",
    "Alemão": "de",
    "Japonês": "ja",
    "Coreano": "ko",
    "Chinês": "zh-CN"
}

########################################################################
# PROCESSAMENTO PRINCIPAL
########################################################################

def iniciar_traducao():

    try:

        status_label.configure(
            text="🎤 Gravando..."
        )

        arquivo = gravar_audio()

        status_label.configure(
            text="🧠 Processando..."
        )

        texto_original = transcrever_audio(
            arquivo
        )

        idioma_detectado = detect(
            texto_original
        )

        idioma_destino_nome = combo_destino.get()

        idioma_destino = IDIOMAS[
            idioma_destino_nome
        ]

        traducao = traduzir_texto(
            texto_original,
            idioma_destino
        )

        textbox_original.delete(
            "1.0",
            "end"
        )

        textbox_original.insert(
            "1.0",
            texto_original
        )

        textbox_traducao.delete(
            "1.0",
            "end"
        )

        textbox_traducao.insert(
            "1.0",
            traducao
        )

        historico.insert(
            "end",
            f"\n[{idioma_detectado}] {texto_original}"
        )

        historico.insert(
            "end",
            f"\n[{idioma_destino}] {traducao}\n"
        )

        arquivo_audio = gerar_audio(
            traducao,
            idioma_destino
        )

        status_label.configure(
            text="🔊 Reproduzindo..."
        )

        reproduzir_audio(
            arquivo_audio
        )

        status_label.configure(
            text="✅ Tradução concluída"
        )

    except Exception as e:

        status_label.configure(
            text=f"Erro: {str(e)}"
        )

########################################################################
# THREAD
########################################################################

def executar():

    thread = threading.Thread(
        target=iniciar_traducao
    )

    thread.start()

########################################################################
# INTERFACE
########################################################################

ctk.set_appearance_mode("dark")

app = ctk.CTk()

app.title(
    "Comunicador Universal"
)

app.geometry(
    "900x700"
)

titulo = ctk.CTkLabel(
    app,
    text="🌎 Comunicador Universal",
    font=("Arial", 24, "bold")
)

titulo.pack(
    pady=20
)

combo_destino = ctk.CTkOptionMenu(
    app,
    values=list(
        IDIOMAS.keys()
    )
)

combo_destino.pack(
    pady=10
)

combo_destino.set(
    "Inglês"
)

botao = ctk.CTkButton(
    app,
    text="🎤 Falar",
    command=executar,
    height=50
)

botao.pack(
    pady=20
)

status_label = ctk.CTkLabel(
    app,
    text="Pronto"
)

status_label.pack()

label1 = ctk.CTkLabel(
    app,
    text="Texto Original"
)

label1.pack()

textbox_original = ctk.CTkTextbox(
    app,
    height=100
)

textbox_original.pack(
    fill="x",
    padx=20
)

label2 = ctk.CTkLabel(
    app,
    text="Tradução"
)

label2.pack()

textbox_traducao = ctk.CTkTextbox(
    app,
    height=100
)

textbox_traducao.pack(
    fill="x",
    padx=20
)

label3 = ctk.CTkLabel(
    app,
    text="Histórico"
)

label3.pack()

historico = ctk.CTkTextbox(
    app,
    height=200
)

historico.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=10
)

app.mainloop()