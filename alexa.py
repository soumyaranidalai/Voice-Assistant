import speech_recognition as sr  
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import pyjokes
import sys 

#pyAudio
# pywhtakit
# pyjokes
# wikipwdia
# openweatherAPI
listener = sr.Recognizer()
def engine_talk(text):
    engine.say(text)
    engine.runAndWait()
engine = pyttsx3.init()
# engine.say('I am your Helper')
# engine.say('How can I help You?')
# engine.runAndWait()

def user_commands():

    try:
        with sr.Microphone() as source:
            print("Start Speaking !!")
            voice = listener.listen(source)
            command = listener.recognize_google(voice)
            command = command.lower()
            if 'alexa' in command:
                command = command.replace('alexa','')
                print(command)
    except:
        pass 
    return command

def run_alexa():
    command = user_commands()
    if 'play' in command:
        song = command.replace('play','')
        # print("New command is" +command)
        # print('the bot is telling us : playing' +command)
        engine_talk('playing'+song)
        pywhatkit.playonyt(song)
    elif 'time' in command:
        time = datetime.datetime.now().strftime('%I:%M%p')
        engine_talk('the current time is' +time)
    elif 'who is' in command:
        name = command.replace('who is','')
        info = wikipedia.summary(name,1)
        print(info)
        engine_talk(info)
    elif 'joke' in command:
        engine_talk(pyjokes.get_joke())
    elif 'stop' in command:
        sys.exit()
    else:
        engine_talk('I could not hear properly')

run_alexa()