from services.tts_service import TTSService


class VoiceAgent:

    def __init__(self):

        self.tts = TTSService()

    def speak(self, text: str):
        """
        Converts text to speech.
        Raises exceptions for error handling in the caller.
        """
        try:
            audio_path = self.tts.text_to_speech(text)
            return audio_path
        except Exception as e:
            print(f"Error in VoiceAgent.speak(): {str(e)}")
            raise

    def delete(self, audio_path: str):
        """
        Safely deletes audio file.
        """
        try:
            self.tts.delete_audio(audio_path)
        except Exception as e:
            print(f"Error in VoiceAgent.delete(): {str(e)}")