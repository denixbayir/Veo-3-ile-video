from gtts import gTTS
import os
from moviepy import AudioFileClip, ImageClip

# 1. Generate Audio
text = "Bitene çocuk olsun iki ekmek almaya gidiyorum"
print(f"Lyrics: {text}")

tts = gTTS(text=text, lang='tr')
audio_filename = "sarki.mp3"
tts.save(audio_filename)
print(f"Audio saved as {audio_filename}")

# 2. Generate Video
image_filename = "263da617-9529-452f-b009-9711e73b56ac.jpeg"
video_filename = "sarki.mp4"

if os.path.exists(image_filename):
    print("Generating video...")
    
    # Load audio
    audio_clip = AudioFileClip(audio_filename)
    
    # Load image and set duration to match audio
    video_clip = ImageClip(image_filename).with_duration(audio_clip.duration)
    
    # Set audio to video
    video_clip = video_clip.with_audio(audio_clip)
    
    # Write video file
    video_clip.write_videofile(video_filename, fps=24)
    print(f"Video saved as {video_filename}")
else:
    print(f"Image file {image_filename} not found. Cannot generate video.")
