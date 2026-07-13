from faster_whisper import WhisperModel


class WhisperService:

    def __init__(self):

        print("Loading Faster-Whisper Model...")

        self.model = WhisperModel(
            "base",
            device="cpu",
            compute_type="int8"
        )

        print("Whisper Model Loaded Successfully!")

    def transcribe(self, audio_path: str) -> str:

        try:

            if not audio_path:
                raise ValueError("Audio path is required")

            segments, info = self.model.transcribe(
                audio_path,
                language="en",
                task="transcribe",
                beam_size=1,
                vad_filter=True,
                condition_on_previous_text=False
            )

            print("\n" + "=" * 80)
            print("Detected Language :", info.language)
            print("Language Probability :", info.language_probability)
            print("=" * 80)

            transcript = ""

            for segment in segments:

                print(segment.text)

                transcript += segment.text + " "

            transcript = transcript.strip()

            print("\nFinal Transcript:")
            print(transcript)
            print("=" * 80)

            return transcript

        except Exception as e:

            print(f"Error in WhisperService.transcribe(): {str(e)}")

            raise