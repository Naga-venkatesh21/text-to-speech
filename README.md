Text-to-Speech Conversion Using pyttsx3

This project demonstrates how to convert text to speech using the pyttsx3 library in Python. pyttsx3 is a text-to-speech conversion library that works offline and supports multiple platforms (Windows, macOS, and Linux).

Features

Converts text to speech.

Allows customization of speech rate and volume.

Supports different voices (male and female).

Requirements

To run this project, you will need to install the pyttsx3 library. You can install it via pip:

pip install pyttsx3

How to Run

Clone or Download the Repository:

Clone or download the code to your local machine.

Install pyttsx3:
Install the required library using pip if you haven't already:

pip install pyttsx3


Create the Python Script:
Save the following Python code in a file (e.g., text_to_speech.py).

Run the Python Script:
Execute the Python script using the following command in your terminal/command prompt:

python text_to_speech.py


Output:
The program will read the text aloud that is specified in the script.

Code Explanation
1. Initializing the Engine:
engine = pyttsx3.init()


This initializes the pyttsx3 speech engine.

2. Setting Properties:

Speech Rate: Controls the speed of speech.

engine.setProperty('rate', 150)


The default rate is usually 200 words per minute, and this can be adjusted to make the speech slower or faster.

Volume: Controls the volume of the speech (0.0 to 1.0).

engine.setProperty('volume', 1)

3. Setting the Voice:
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # 1 for female, 0 for male


The script retrieves the available voices on your machine and selects the voice based on the index. Typically, voices[0] is male, and voices[1] is female (this might vary based on your system).

4. Text to Speech:
engine.say(text)


The say() method is used to convert the text string into speech.

5. Processing the Speech:
engine.runAndWait()


This command processes the speech commands and waits for them to finish before continuing.

Customizations

Change Speech Rate: You can modify the rate property to control the speed of speech.

Change Volume: Modify the volume property to adjust the loudness (from 0.0 for mute to 1.0 for maximum volume).

Change Voice: You can select different voices available on your system. Use the following code to list all available voices:

voices = engine.getProperty('voices')
for voice in voices:
    print(voice.id)


You can then set the voice by modifying the index
