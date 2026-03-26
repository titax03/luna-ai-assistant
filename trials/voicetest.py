import edge_tts
import asyncio
import pygame

async def speak_async(text):
    communicate = edge_tts.Communicate(text, "zh-CN-XiaoxiaoNeural")
    await communicate.save("voice.mp3")

    pygame.mixer.init()
    pygame.mixer.music.load("voice.mp3")
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        pass

def speak(text):
    print("LUNA:", text)
    asyncio.run(speak_async(text))
    
    
speak("Hello sir. I am Luna. How can I help you today?")