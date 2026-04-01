import speech_recognition as sr
from deep_translator import GoogleTranslator
from gtts import gTTS
import pygame
import os
import time

languages = {
    "1": ("English", "en"),
    "2": ("Hindi", "hi-IN"),
    "3": ("Bengali", "bn-IN"),
    "4": ("Nepali", "ne-NP"),
    "5": ("Tamil", "ta-IN"),
    "6": ("Telugu", "te-IN"),
    "7": ("Marathi", "mr-IN"),
    "8": ("Kannada", "kn-IN")
}

recognizer = sr.Recognizer()

while True:

    print("\nSelect INPUT language:")
    for key, value in languages.items():
        print(f"{key}. {value[0]}")

    input_choice = input("Enter input language number: ")
    input_lang = languages.get(input_choice, ("English", "en"))[1]

    print("\nSelect OUTPUT language:")
    for key, value in languages.items():
        print(f"{key}. {value[0]}")

    output_choice = input("Enter output language number: ")
    output_lang = languages.get(output_choice, ("English", "en"))[1]

    with sr.Microphone() as source:
        print("\nSpeak now...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio, language=input_lang)
        print("You said:", text)

        translated = GoogleTranslator(
            source='auto',
            target=output_lang.split("-")[0]
        ).translate(text)

        print("Translated:", translated)

        tts_lang = output_lang.split("-")[0]
        tts = gTTS(translated, lang=tts_lang)

        filename = "output.mp3"
        tts.save(filename)

        pygame.mixer.init()
        pygame.mixer.music.load(filename)
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            time.sleep(1)

        pygame.mixer.quit()
        os.remove(filename)

    except Exception as e:
        print("Error:", e)

    choice = input("\nContinue? (y/n): ")

    if choice.lower() != 'y':
        print("Exiting program...")
        break