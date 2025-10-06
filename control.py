# I am awesome!#listening to your mouse
#controlling your keyboard
#listening to your keyboard --will be finally used in our keylogger

from pynput.mouse import Controller
from pynput.keyboard import Controller
#Controlling your mouse
#(left to right, top to bottom)
#From top left of the screen you can imagine the top-left to be (0,0)
def control_mouse():
    mouse=Controller()
    mouse.position=(100,20)

def control_keyboard():
    keyboard=Controller()
    keyboard.type("I am awesome!")

control_keyboard()