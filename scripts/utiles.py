import tkinter
import pygame
import shutil
import os




root = tkinter.Tk()
max_sizes = root.winfo_screenwidth(), root.winfo_screenheight()
    # trying to add options for different sizes of screen, don't know if i should do it here but seems like best
    #place as it can always be imported inside every other file
def screen_res(sizes, w_res):
    width = sizes[0]
    height = sizes[1]

    if (w_res.count(1)) > 1 or (w_res.count(1)) == 0:
        print("Error with resolutions")

    if w_res == [1,0,0]:
        scale = min(height//9,width//16)
        print(f"height:{(height//9)*9} and width:{(width//16)*16}")
        return (scale*16,scale*9)

    elif w_res == [0,1,0]:
        scale = min(height//4,width//3)
        return (scale * 4, scale*3)

    elif w_res == [0,0,1]:
        sc_height = root.winfo_screenheight()
        sc_width = root.winfo_screenwidth()
        print(f"height:{sc_height} and width{sc_width}")
        return (sc_width,sc_height)
#returns the changed sizes - that will be included in screen.blit




def move_photos():
    Files = os.listdir(r"C:\Users\megal\Documents\code\python\THe grind\pictures")
    Files.sort()
    try:
        last = Files[-1]
        hello = last[10:]
        hi = hello[:-4]
        count = int(hi)
    except:
        count = 0 

#   changes
    #need a conversion to int -through concatatination as last number

    #hello = last[10:]
    #hi = hello[:-4]
    #count = int(hi)
    #print (count)
    #print (Files)



move_photos()