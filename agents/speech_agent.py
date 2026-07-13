from utils.audio import AudioRecorder
from services.whisper_service import WhisperService


class SpeechAgent:
    """
    Handles complete Speech-to-Text workflow.
    """

    def __init__(self):

        self.audio_recorder = AudioRecorder(duration=5)
        self.whisper_service = WhisperService()

    def listen(self):
        """
        Records user voice and converts it to text.
        Raises exceptions for error handling in the caller.
        """

        try:
            # Record Audio
            audio_path = self.audio_recorder.record_audio()

            # Convert Speech to Text
            text = self.whisper_service.transcribe(audio_path)

            # Delete Temporary Audio File
            self.audio_recorder.delete_audio(audio_path)

            return text.strip() if text else ""
        
        except Exception as e:
            print(f"Error in SpeechAgent.listen(): {str(e)}")
            raise