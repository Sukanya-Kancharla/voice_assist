from utils.audio import AudioRecorder

recorder = AudioRecorder(duration=5)

audio_path = recorder.record_audio()

print(audio_path)