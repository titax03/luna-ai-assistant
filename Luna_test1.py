import speech_recognition as sr
#voices
import edge_tts
import asyncio
import pygame
#ai
import requests
import time
import uuid
import os
import threading

VOICE_FOLDER = "luna_voicetemp"
is_speaking = False

# Brain
def ask_llm(prompt):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            }
        )
        return response.json()["response"]
    except:
        return "Sorry sir, my brain is not connected."

# Voice
# Initialize engine ONCE to prevent drivers from getting stuck
pygame.mixer.init()
VOICE = "zh-CN-XiaoxiaoNeural"   # replace with the voice you selected

async def speak_async(text):
    filename = os.path.join(VOICE_FOLDER, f"voice_{uuid.uuid4().hex}.mp3")

    try:
        communicate = edge_tts.Communicate(text, VOICE)
        await communicate.save(filename)

        pygame.mixer.music.load(filename)
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            await asyncio.sleep(0.1)

    finally:
        try:
            pygame.mixer.music.unload()
        except:
            pass

        if os.path.exists(filename):
            try:
                os.remove(filename)
            except:
                pass

def speak(text):
    threading.Thread(target=run_speech, args=(text,), daemon=True).start()
    
    
def run_speech(text):
    global is_speaking

    is_speaking = True
    print("LUNA:", text)

    asyncio.run(speak_async(text))

    is_speaking = False
def stop_speaking():
    global is_speaking

    if is_speaking:
        pygame.mixer.music.stop()
        is_speaking = False

def listen():
    r = sr.Recognizer()
    mic = sr.Microphone()
    with mic as source:
        print("Listening...")
        # Reduce noise duration to make it snappier
        r.adjust_for_ambient_noise(source, duration=0.5)
        try:
            # Timeout ensures it doesn't hang forever
            audio = r.listen(source, timeout=5, phrase_time_limit=8)
            text = r.recognize_google(audio)
            return text.lower()
        except sr.UnknownValueError:
            return None # Return None instead of error string for smoother loops
        except sr.WaitTimeoutError:
            return None

# Main Loop
speak("Hello sir, LUNA is online.")

while True:
    # 1. Passive Mode: Wait for 'Luna'
    print("...Waiting for Wake Word 'Luna'...")
    wake_command = listen()

    if wake_command and ("luna" in wake_command):
        # 2. Active Mode: Wake Word Detected
        stop_speaking()
        speak("Yes sir?")
        
        # Now listen for the actual command
        query = listen()
        
        if query:
            print(f"You said: {query}")
            
            # Exit Command
            if any(word in query for word in ["exit", "quit", "stop","goodbye", "shut down", "shutdown", "bye"]):
                print("Goodbye sir!")
                break
            
            # Process with Brain
            try:
                bot_text = ask_llm(query)
                
                if bot_text:
                    speak(bot_text)
                else:
                    speak("I didn't have a response for that.")

                
                time.sleep(4) 
                
            except Exception as e:
                print(f"Error: {e}")
                speak("I am having trouble connecting to the server.")
                time.sleep(5)