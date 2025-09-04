# Import text-to-speech library
import pyttsx3
import pyttsx3.driver
import os
# Import speech recognition library
import speech_recognition as sr
import random
import webbrowser
import datetime
from plyer import notification  
import pyautogui
import wikipedia
import pywhatkit
import threading
import time
import user_config
import google_request as ai
import mtranslate

# Initialize the pyttsx3 engine (for speaking)
engine = pyttsx3.init()

# Configure voice, rate and volume
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)   # try voices[1] if no sound
engine.setProperty('rate', 170)             # speaking speed
engine.setProperty('volume', 1)             # max volume

# Function to speak text
def speak(audio):
    engine.say(audio)
    engine.runAndWait()

# Function to take voice command
def command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Say something...")
        r.adjust_for_ambient_noise(source)   # reduce background noise
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio, language='en-in')
        text = mtranslate.translate(text, to_language="hi-in")
        print("You said:", text)
        return text  # <-- return the text here
    
    except sr.UnknownValueError:
        print("Sorry, could not understand the audio.")
        speak("Sorry, I could not understand the audio.")
        return None
    except sr.RequestError as e:
        print("Could not request results; check your internet connection.", e)
        speak("Could not request results; please check your internet connection.")
        return None

# Main process loop
def main_process():
    while True:
        request = command()
        if request:
            request = request.lower()
            print(f"[DEBUG] Received: {request}")  # 👈 shows exactly what Google heard

            # Greeting detection (multiple variations)
            if any(word in request for word in ["hello", "hi", "hey", "hallo", "hullo"]):
                speak("Welcome Samarth Sir, How are you?")

            elif "play music" in request:
                speak("Playing music...")
                songs = random.randint(1, 5)
                if songs == 1:
                    webbrowser.open("https://youtu.be/ft73AFizs-A?feature=shared")
                elif songs == 2:
                    webbrowser.open("https://youtu.be/kJQP7kiw5Fk?feature=shared")
                elif songs == 3:
                    webbrowser.open("https://youtu.be/fm-nXA-K0Dg?feature=shared")
                elif songs == 4:
                    webbrowser.open("https://youtu.be/yDk7k06-E4w?feature=shared")
                elif songs == 5:
                    webbrowser.open("https://youtu.be/qdpXxGPqW-Y?feature=shared")

            elif "time" in request:
                now_time = datetime.datetime.now().strftime("%I:%M %p")
                speak("Current Time is " + now_time)

            elif 'date' in request:
                now_date = datetime.datetime.now().strftime("%d:%m")
                speak("Date is "+now_date)

            elif 'new task' in request:
                task = request.replace("new task" , "")
                task = task.strip()
                if task!= "":
                    speak("Adding task "+task)
                    with open ("todo_list.txt" , "a") as file:
                        file.write( task + "\n" )
            
            elif 'speak task' in request:
                with open ("todo_list.txt","r") as file:
                    speak("wrok we have to do today is" +file.read())
            
            elif "delete task" in request:
                task = request.replace("delete task", "").strip()
                with open("todo_list.txt", "r") as file:
                    tasks = file.readlines()

                if task + "\n" in tasks:
                    tasks.remove(task + "\n")
                    with open("todo_list.txt", "w") as file:   # overwrite updated list
                        file.writelines(tasks)
                    speak("Task deleted: " + task)
                else:
                    speak("Task not found")

            elif "show notification" in request:
                with open ("todo_list.txt","r") as file:
                    tasks = file.read()
                notification.notify(
                    title = "Todays work ",
                    message = tasks
                )
            
            elif "open youtube" in request:
                webbrowser.open("www.youtube.com")
            
            elif "open" in request:
                query = request.replace("open" , "") 
                pyautogui.press("super")
                pyautogui.typewrite(query)       
                pyautogui.sleep(2)
                pyautogui.press("enter")     

            elif "search wikipedia" in request:
                # Extract topic by removing "search wikipedia" and "about"
                query = request.replace("search wikipedia", "").replace("about", "").strip()
                
                if query == "":
                    speak("Please tell me what to search on Wikipedia.")
                else:
                    try:
                        # Get 2-sentence summary
                        result = wikipedia.summary(query, sentences=2)
                        
                        # Speak the result
                        speak(result)
                        
                        # Print safely in Windows console
                        try:
                            print(result.encode('utf-8', errors='ignore').decode())
                        except:
                            print("Result contains characters that cannot be displayed in this console.")
                    
                    except wikipedia.DisambiguationError as e:
                        speak("Your search is too general. Please be more specific. Some options are: " + ", ".join(e.options[:5]))
                    
                    except wikipedia.PageError:
                        speak("Sorry, I could not find any results for " + query)

            elif "search google" in request:
                request = request.replace("jarvis" , "")
                request = request.replace("search google" , "")
                webbrowser.open("https://www.google.com/search?q="+request)

            elif "send whatsapp" in request:
                speak("Sending WhatsApp message")
                pywhatkit.sendwhatmsg_instantly("+9172184546503", "Hi Samarth, message from J.A.R.V.I.S", 15, True, 5)
            
            elif any(phrase in request for phrase in ["ask ai", "ascii", "ai"]):
                query = request.replace("jarvis", "")
                query = query.replace("ask ai", "")
                query = query.replace("ascii", "")
                query = query.replace("ai", "")
                query = query.strip()

                if query:  # avoid empty queries
                    print(f"[DEBUG] Sending to Gemini: {query}")
                    response = ai.send_request(query)
                    print(f"[DEBUG] Final AI Response: {response}")
                    speak(response)

            elif any(word in request for word in ["stop", "exit", "quit"]):
                speak("Goodbye Samarth Sir.")
                break

# Run the program
main_process()
