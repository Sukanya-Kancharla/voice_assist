import sounddevice as sd
import soundfile as sf
from faster_whisper import WhisperModel

SAMPLE_RATE = 16000
DURATION = 5

model = WhisperModel(
    "base",
    device="cpu",
    compute_type="int8"
)


def listen():
    print("🎤 Speak now...")

    recording = sd.rec(
        int(DURATION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="float32"
    )

    sd.wait()

    sf.write("temp.wav", recording, SAMPLE_RATE)

    print("✅ Recording complete")

    segments, info = model.transcribe("temp.wav")

    text = ""

    for segment in segments:
        text += segment.text

    return text.strip()