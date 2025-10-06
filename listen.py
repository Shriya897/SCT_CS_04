#Real time position of mouse
from pynput.keyboard import Listener

def writetofile(x, y):
    print('Position of current mouse{0}'.format((x,y)))
with Listener(on_move=writetofile) as l:
    l.join()#add single quotes to every letter typed and joins the word together