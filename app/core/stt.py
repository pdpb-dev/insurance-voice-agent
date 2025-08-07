import whisper
import os
from typing import Optional

class SpeechToText:
    def __init__(self, model_name: str = "base"):
        """
        Initialize the Whisper model.
        Use "tiny", "base", "small", "medium", or "large" based on accuracy/performance tradeoff.
        """
        self.model = whisper.load_model(model_name)

    def transcribe(self, audio_path: str) -> Optional[str]:
        """
        Transcribe the audio file to text using Whisper.
        :param audio_path: Path to the audio file (WAV, MP3, M4A, etc.)
        :return: Transcribed text or None if failed
        """
        try:
            result = self.model.transcribe(audio_path)
            return result.get("text", "").strip()
        except Exception as e:
            print(f"STT transcription error: {e}")
            return None
