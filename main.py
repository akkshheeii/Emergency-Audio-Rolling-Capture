import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write
import datetime


s = 44100
b = 10
a = 10
audiobuffer = []
t = False
secondhalf = []
max = 0

def callback(indata, frames, time, status):
    global t, max

    chunk = indata.copy()

    if not t:
        audiobuffer.append(chunk)

        max_chunks = int(b * s / frames)

        if len(audiobuffer) > max_chunks:
            audiobuffer.pop(0)

        volume = np.max(np.abs(chunk))
        max = volume
        if volume > 0.2:
            t = True
            print("Loud sound detected")

    else:
        secondhalf.append(chunk)


print("Listening...")

stream = sd.InputStream(
    samplerate=s,
    channels=1,
    callback=callback
)

stream.start()

while not t:
    sd.sleep(100)


print("Recording 10 seconds after the sound")
sd.sleep(a * 1000)

stream.stop()

before_audio = np.concatenate(audiobuffer, axis=0)
after_recording = np.concatenate(secondhalf, axis=0)

final_audio = np.concatenate(
    [before_audio, after_recording],
    axis=0
)
time = datetime.datetime.now().strftime("%d%m%y %H%M%S")
print(time)
write(
    f'EmergencyFile - {time}.wav',
    s,
    final_audio
)


print("Saved")
