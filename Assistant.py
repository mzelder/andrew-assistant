from openai import OpenAI
from elevenlabs import ElevenLabs
from elevenlabs.play import play
from Role import Role
import os
import winsound

openAI = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
el = ElevenLabs(api_key=os.getenv("EL_API_KEY"))

class Assistant:
    def __init__(self):
        self.conversation = []

    def speech_to_text(self, file) -> str:
        audio = open(file, "rb")
        transcription = openAI.audio.transcriptions.create(
            model="whisper-1",
            file=audio
        )

        return transcription.text
    
    def text_to_speech(self, text) -> None:
        audio = el.text_to_speech.convert(
            text=text,
            voice_id="Xb7hH8MSUJpSbSDYk0k2",
            model_id="eleven_multilingual_v2",
            voice_settings={
                "stability": 0.9,
                "similarity_boost": 0.85,
                "style": 0.25,
                "speaker_boost": True,
            }
        )
        play(audio)

    def add_to_history(self, prompt: str, role: Role):
        self.conversation.append({
            "role": role, "content": prompt
        })

    def answer(self, prompt) -> str:
        self.add_to_history(prompt, Role.USER.value)
        response = openAI.responses.create(
            model="gpt-5.2",
            input = self.conversation,
            tools=[
                { "type": "web_search" }
            ]
        )
        self.add_to_history(response.output_text, Role.ASSISTANT.value)

        return response.output_text

    def play_start_sound(self):
        winsound.PlaySound("start_sound.wav", winsound.SND_FILENAME)