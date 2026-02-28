from Assistant import Assistant
from AudioRecorder import AudioRecorder

def main():
    ass = Assistant()
    recorder = AudioRecorder()

    while True:
        recorder.record(2)
        text = ass.speech_to_text(recorder.file_name)

        if recorder.is_containing_start_word(text):
            ass.play_start_sound()
            recorder.record(10)
            text = ass.speech_to_text(recorder.file_name)
            response = ass.answer(text)
            ass.text_to_speech(response) 

if __name__ == "__main__":
    main()

#CLuTGacrAhcIhaJslbXt