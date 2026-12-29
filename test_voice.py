import unittest
from unittest.mock import MagicMock, patch
import sys
import runpy


class Voice(unittest.TestCase):
    def test_one_call(self):
        modules = {key: MagicMock() for key in ("openai","speech_recognition","pyaudio","gtts","playsound")}
        with patch.dict(sys.modules, modules):
            app = runpy.run_path("ProjectAi.py")
            recognizer = modules["speech_recognition"].Recognizer.return_value
            recognizer.recognize_google.return_value = "hello"
            self.assertEqual(app["recognize_speech"](), "hello")
            recognizer.recognize_google.assert_called_once()
            app["play_audio_file"]()
            modules["playsound"].playsound.assert_called_once_with("response.mp3", block=True)
