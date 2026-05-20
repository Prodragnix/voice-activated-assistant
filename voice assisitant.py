import pyttsx3
import speech_recognition as sr
from datetime import datetime

def speak(text):
    engine=pyttsx3.init()
    engine.setProperty('rate',150)
    engine.say(text)
    engine.runAndWait()

def get_audio():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print('Speak now...')
        audio=r.listen(source)
        try:
            command=r.recognize_google(audio)
            print(f'Here is what you said:\n {command}')
            return command.lower()    
        except sr.UnknownValueError:
            print('ERROR: Could not understand!')
        except sr.RequestError:
            print('ERROR: Could not connect to API!')
    return ''

def respond(command):
    if 'hello' in command:
        speak('Hi there. How can I help you?')
    elif 'your name' in command:
        speak('Hello, I am your voice assistant, named John.')
    elif 'time' in command:
        now=datetime.now()
        speak(f'The exact time is {now}')
    elif 'exit' in command or 'stop' in command:
        speak('OK. See you later! Bye!')
        return False 
    else:
        speak('I did not understand, please try again.')
    return True

def main():
    speak('Voice assistant activated!')
    while True:
        listen=get_audio()
        if listen and not respond(listen):
            break

main()
            