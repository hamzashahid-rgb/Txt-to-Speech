import pyttsx3

engine = pyttsx3.init()
text = "Hello this is artificial intelligence class."
engine.save_to_file(text, "offline_tts_msg.mp3")
engine.runAndWait()
print("Saved: offline_tts_msg.mp3")