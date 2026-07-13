from utils.audio import AudioRecorder
from services.whisper_service import WhisperService

recorder = AudioRecorder()

audio_path = recorder.record_audio()

print("\nAudio File:", audio_path)

whisper = WhisperService()

text = whisper.transcribe(audio_path)

print("\n========================")
print("Recognized Text:")
print(text)
print("========================")