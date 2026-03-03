import pyaudio
import pydub

FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 44100
CHUNK = 1024

audio = pyaudio.PyAudio()

stream = audio.open(format=FORMAT,
                    channels=CHANNELS,
                    rate=RATE,
                    input=True,
                    frames_per_buffer=CHUNK)

print("Listening...")

try:
    while True:
        data = stream.read(CHUNK)

except KeyboardInterrupt:
    print("Stopped.")
except:
    print("An unkown error occured!")

stream.stop_stream()
stream.close()
audio.terminate()
