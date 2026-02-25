import logging
import sys
import glob
import os

# Program specific imports from PyPI
import keyboard

# Importing specific functions from the src package
from src.capture import capture_screen
from src.utils.logger import setup_logger
from src.speech import speak
from src.analysis import content_analysis, windows_analysis
from src.sound import start_sound, recieved_sound, completed_sound, exit_sound

def analyze_screen():
    '''
    Analyzes the screen, including images, diagrams etc. and describes them in text.
    '''
    logger.info("Started screen analysis")
    
    recieved_sound()
    image = capture_screen()

    if image is None:
        speak("Couldn't capture screen")
        logger.error("Couldn't capture screen")
        return

    # Analyze
    speak("Analyzing the screen, please wait")
    response = content_analysis(image)

    if response is None:
        speak("Screen analysis failed")
        logger.error("Screen analysis failed")
        return

    # Speaking the response
    completed_sound()
    speak(response)

    logger.info("Screen analysis completed")

def describe_windows():
    '''
    Describes the open windows on the screen, their layouts and content.
    '''
    logger.info("Started describe window")

    recieved_sound()
    image = capture_screen()

    if image is None:
        speak("Couldn't capture screen")
        logger.error("Couldn't capture screen")
        return

    # Analyze
    speak("Analyzing the windows, please wait")
    response = windows_analysis(image)

    if response is None:
        speak("Window analysis failed")
        logger.error("Window analysis failed")
        return

    # Speaking the response
    completed_sound()
    speak(response)

    logger.info("Describe window completed")

def on_exit():
    '''
    Controlled exit of the program, ensuring that everything is logged and cleaned up properly.
    '''
    logger.info("Exiting program")
    
    speak("Exiting screen echo. Goodbye!")
    exit_sound()

    logger.info("Session terminated by user")

    sound_files = 'logs/speech/*.wav'
    r = glob.glob(sound_files)
    for i in r:
        os.remove(i)
    sys.exit(0)

def main():
    global logger

    from config import HOTKEY_ANALYZE, HOTKEY_WINDOWS, HOTKEY_EXIT
    # press ctrl+shift+z to print "Hotkey Detected" 
    # keyboard.add_hotkey('ctrl + shift + z', capture_screen, args =()) 

    # keyboard.wait('esc')
    logger = setup_logger()
    logger.info("Session started")

    start_sound()
    speak("Screen echo started.")

    keyboard.add_hotkey(HOTKEY_ANALYZE, analyze_screen)
    keyboard.add_hotkey(HOTKEY_WINDOWS, describe_windows)

    # when the hotkey is pressed, the program will exit
    keyboard.wait(HOTKEY_EXIT)
    on_exit()

    return

if __name__ == "__main__":
    main()