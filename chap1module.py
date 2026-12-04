'''import pyttsx3
# Initialize the TTS engine
engine = pyttsx3.init()
# Convert text to speech
engine.say("how are you baadal")
# Wait for the speech to finish
engine.runAndWait() '''

import pyttsx3
engine = pyttsx3.init()
# Get and set the speaking rate
rate = engine.getProperty('rate')
print(f"Current speaking rate: {rate}")
engine.setProperty('rate', 125)
# Get and set the volume level
volume = engine.getProperty('volume')
print(f"Current volume level: {volume}")
engine.setProperty('volume', 1.0)
# Get and set the voice (0 for male, 1 for female)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)
engine.say(" ladies and gentleman you are not ready for this ")
engine.say(f"My current speaking rate is {rate}")
engine.runAndWait()