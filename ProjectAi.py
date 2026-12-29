__author__ = "Ajay Prakash"
__email__ = "ajayprakashk7@gmail.com"
__copyright__ = "Copyright (C) 2023 by Ajay Prakash"
__license__ = "MIT License"
__version__ = "1.0.0"
from openai import OpenAI
import os
import pyaudio
import speech_recognition as sr
from gtts import gTTS
from playsound import playsound

# settings and keys
language = 'en'

def recognize_speech():
    # obtain audio from the microphone
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Say something!")
        audio = r.listen(source)

    # recognize speech using Google Speech Recognition
    try:
        # for testing purposes, we're just using the default API key
        # to use another API key, use `r.recognize_google(audio, key="GOOGLE_SPEECH_RECOGNITION_API_KEY")`
        # instead of `r.recognize_google(audio)`
        # convert the audio to text
        speech = r.recognize_google(audio)
    except sr.UnknownValueError:
        print("Google Speech Recognition could not understand audio")
        speech = ""
    except sr.RequestError as e:
        print("Could not request results from Google Speech Recognition service; {0}".format(e))
        speech = ""

    return speech

def chatgpt_response(prompt):
    # send the converted audio text to chatgpt
    client = OpenAI()
    return client.responses.create(model=os.environ["OPENAI_MODEL"], input=prompt).output_text

def generate_audio_file(text):
    # convert the text response from chatgpt to an audio file 
    audio = gTTS(text=text, lang=language, slow=False)
    # save the audio file
    audio.save("response.mp3")

def play_audio_file():
    # play the audio file
    playsound("response.mp3", block=True)

def main():
    developer_name = "Ajay Prakash"
    # run the program in a loop
    while True:
        prompt = recognize_speech()
        if prompt == "":
            continue
        if "introduce yourself" in prompt.lower():
            generate_audio_file(f"Hello, I am a chatbot created by {developer_name}")
            play_audio_file()
            continue
        message = chatgpt_response(prompt)
        print(message)
        generate_audio_file(message)
        play_audio_file()

if __name__ == "__main__":
    main()
