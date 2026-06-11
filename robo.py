import os

# this module allows python to communicate with windows:
# with this it can run terminal commands
# it can open apps 
# and can interact with system commands

# import os : it loads OS-related functions into memory. os.system() is one of the function

if __name__ == '__main__':   #for a smaller project it is not necessary line

    print("Welcome to robo speaker")

    while True:

        x = input("tell me what you wanna print: ")

        if x == "stop":
            break

        command = f'powershell -Command "Add-Type -AssemblyName System.Speech; (New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'{x}\');"'

        os.system(command)    #This executes the command in Windows.
'''
powershell -Command
Tells Windows:run this PowerShell command

Add-Type -AssemblyName System.Speech : 
Loads Windows speech library.
Without this, speaking functionality is unavailable.

New-Object System.Speech.Synthesis.SpeechSynthesizer :
Creates speech engine object. but in powershell

.Speak('hello') :
Tells speech engine to speak text.
'''