from kokoro import KPipeline
import soundfile as sf
import tempfile
import os


class TTSService:

    def __init__(self):
        print("Loading Kokoro TTS...")

        self.pipeline = KPipeline(lang_code="a")

        print("Kokoro Loaded Successfully!")

    def text_to_speech(
        self,
        text: str,
        voice: str = "af_heart",
        speed: float = 1.0
    ) -> str:
        """
        Convert text to speech.
        Raises exceptions for error handling in the caller.
        """
        try:
            if not text or text.strip() == "":
                raise ValueError("Text is required for TTS")

            generator = self.pipeline(
                text=text,
                voice=voice,
                speed=speed
            )

            temp_file = tempfile.NamedTemporaryFile(
                suffix=".wav",
                delete=False
            )

            audio = None

            for _, _, audio in generator:
                pass

            if audio is None:
                raise ValueError("No audio generated from TTS")

            sf.write(
                temp_file.name,
                audio,
                24000
            )

            return temp_file.name
        
        except Exception as e:
            print(f"Error in TTSService.text_to_speech(): {str(e)}")
            raise

    def delete_audio(self, audio_path: str):
        """
        Safely delete audio file.
        """
        try:
            if audio_path and os.path.exists(audio_path):
                os.remove(audio_path)
        except Exception as e:
            print(f"Error in TTSService.delete_audio(): {str(e)}")