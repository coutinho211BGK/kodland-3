
import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr

import random



words_by_level_pt = {
    "fácil": ["gato", "cachorro", "maçã", "leite", "sol"],
    "médio": ["casa", "escola", "amigo", "janela", "amarelo"],
    "difícil": ["tecnologia", "universidade", "informação", "pronúncia", "imaginação"]
}

words_by_level_us = {
    "fácil": ["cat", "dog", "apple", "milk", "sun"],
    "médio": ["house", "school", "friend", "window", "yellow"],
    "difícil": ["technology", "university", "information", "pronunciation", "imagination"]
}


print("🎤 ===========================")
print("🎮 SPEAK RIGHT")
print("🎤 ===========================")

lista =  input("Escolha o nível (fácil, médio, difícil): ").lower()

if lista not in words_by_level_pt:
    print('nivel invalido')
    exit()
    
pontos = 0
combo = 0
erros = 0

while erros < 3:
    
    indice = random.randint(0, len(words_by_level_pt[lista]) - 1)
    
    palavra = words_by_level_pt[lista][indice]
    
    traducao = words_by_level_us[lista][indice]
    
    print("\n📚 Palavra:", palavra)
    print("🗣️ Pronuncie a tradução em inglês!")
    
    duration = 5
    sample_rate = 44100

    print("🎙️ Gravando...")

    
    recording = sd.rec(
    int(duration * sample_rate), # o número de amostras a serem registradas
    samplerate=sample_rate,      # taxa de amostras
    channels=1,                  # 1 significa gravação mono
    dtype="int16")               # tipo de dados para as amostras registradas
    sd.wait()  # aguardando o término da gravação

    wav.write("output.wav", sample_rate, recording)
    print("Gravação concluída")

    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)

    try:
        recognized = recognizer.recognize_google(audio, language="en-US").lower()
        print('voce disse ', recognized)
        print('resposta certa', traducao)
        
        if recognized == traducao:
            combo += 1
            ganho = 10 + combo

            pontos += ganho

            print("🎉 Acertou!")
            print(f"🔥 Combo: {combo}")
            print(f"⭐ +{ganho} pontos")

        else:
            erros += 1
            combo = 0

            print("❌ Errou!")
            print(f"💔 Erros: {erros}/3")
            
    except sr.UnknownValueError:
        erros += 1
        combo = 0

        print("⚠️ Não consegui entender.")
        print(f"💔 Erros: {erros}/3")

    except sr.RequestError:
        print("🌐 Erro de conexão.")
        
print("\n🏁 GAME OVER")
print(f"⭐ Pontuação final: {pontos}")

if pontos >= 50:
    print("🏆 Excelente!")
elif pontos >= 25:
    print("👍 Muito bom!")
else:
    print("📚 Continue praticando inglês!")
