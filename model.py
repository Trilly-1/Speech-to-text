from transformers import pipeline

asr = pipeline(
    "automatic-speech-recognition",
    model="openai/whisper-small",
    device=-1
)

print("Whisper model loaded successfully")

