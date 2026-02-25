# Different functions for playing sounds when user takes actions, such as taking a analyzing an image.
'''
Sounds gathered at:
https://freesound.org/people/FoolBoyMedia/#packs
'''

def recieved_sound():
    '''
    Plays a sound when the program begins analyzing an image.
    '''
    import playsound3

    playsound3.playsound('assets/sounds/recieved_input.mp3')

def completed_sound():
    '''
    Plays a sound when the program finishes analyzing an image.
    '''
    import playsound3
    
    playsound3.playsound('assets/sounds/completed.mp3')

def exit_sound():
    '''
    Plays a sound when the program exits.
    '''
    import playsound3
    
    playsound3.playsound('assets/sounds/exit.wav')

def start_sound():
    '''
    Plays a sound when the program starts.
    '''
    import playsound3
    
    playsound3.playsound('assets/sounds/start.wav')
