def speak(text):
    '''
    Speaks the description of the screen and windows using text-to-speech.
    '''
    import glob
    import wave
    import winsound
    from piper import PiperVoice
    import datetime

    CURRENT_TIME = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    voice = PiperVoice.load("assets/voices/en_US-hfc_female-medium.onnx")
    filename = f"logs/speech/{CURRENT_TIME}.wav"
    with wave.open(filename, "wb") as wav_file:
        voice.synthesize_wav(text, wav_file)

    # Play the most recently written file
    latest = max(glob.glob("logs/speech/*.wav"), key=lambda f: f)
    winsound.PlaySound(latest, winsound.SND_FILENAME)


