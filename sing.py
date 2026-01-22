from gtts import gTTS
import os

text = "Bitene çocuk olsun iki ekmek almaya gidiyorum"
print(text)

tts = gTTS(text=text, lang='tr')
tts.save("sarki.mp3")
print("Audio saved as sarki.mp3")
