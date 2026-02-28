import sounddevice as sd
from scipy.io.wavfile import write
import wavio as wv
import re

class AudioRecorder: 
    def __init__(self):
        self.freq = 44100
        self.file_name = "recording1.wav"

    def record(self, duration: int):
        print("recording")
        recording = sd.rec(int(duration * self.freq), 
                        samplerate=self.freq, channels=2)
        sd.wait()
        write("recording0.wav", self.freq, recording)
        wv.write(self.file_name, recording, self.freq, sampwidth=2)

    def is_containing_start_word(self, text) -> bool:
        pattern = r"\bcześć\s+andrzej\b"
        if re.search(pattern, text, re.IGNORECASE):
            return True

        return False