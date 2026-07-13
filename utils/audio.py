import sounddevice as sd
import soundfile as sf
import tempfile
import os

class AudioRecorder:

    def __init__(
        self,
        sample_rate=48000,
        channels=1,
        duration=8,
        device=1      # AMD Microphone Array
    ):
        self.sample_rate = sample_rate
        self.channels = channels
        self.duration = duration
        self.device = device

    def record_audio(self):

        print("Recording... Speak now!")

        audio = sd.rec(
            int(self.duration * self.sample_rate),
            samplerate=self.sample_rate,
            channels=self.channels,
            dtype="int16",
            device=self.device
        )

        sd.wait()

        print("Recording Finished")

        temp_file = tempfile.NamedTemporaryFile(
            suffix=".wav",
            delete=False
        )

        sf.write(
            temp_file.name,
            audio,
            self.sample_rate
        )

        print("Saved:", temp_file.name)

        return temp_file.name

    def delete_audio(self, file_path):
        if os.path.exists(file_path):
            os.remove(file_path)