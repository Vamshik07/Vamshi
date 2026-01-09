import asyncio
import os
import edge_tts
import pygame

# voice = "nl-NL-FennaNeural"
voice="en-AU-NatashaNeural"
def remove_file(file_path):
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
    except Exception as e:
        print("File delete error:", e)

async def amain(text, output_file):
    try:
        communicate = edge_tts.Communicate(text, voice)
        await communicate.save(output_file)
    except Exception as e:
        print("TTS error:", e)

def play_audio(file_path):
    try:
        pygame.init()
        pygame.mixer.init()
        sound = pygame.mixer.Sound(file_path)
        sound.play()

        while pygame.mixer.get_busy():
            pygame.time.Clock().tick(5)

        pygame.mixer.quit()
        pygame.quit()

    except Exception as e:
        print("Audio error:", e)

def speak(text, output_file=None):
    if output_file is None:
        output_file = os.path.join(os.getcwd(), "speech.mp3")

    asyncio.run(amain(text, output_file))
    play_audio(output_file)
    remove_file(output_file)

speak("Hello, I'm Lilly")
speak("Hello sir , how may i help you today")