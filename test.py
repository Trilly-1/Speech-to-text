# from model import asr

# result = asr(r"C:\Users\hp\Documents\Python\ShineUp\recording.mp4")
# print(result["text"])

# from model import asr

# result = asr("audio.wav")
# print(result["text"])

from model import asr

result = asr("audio.wav", return_timestamps=True)
print(result["text"])
