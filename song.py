from PIL import Image, ImageTk
import tkinter as tk
import pygame
pygame.mixer.init()

playlist = [
    {
        "title": "Santa Tell Me",
        "artist": "Ariana Grande",
        "song": "Ariana Grande - Santa Tell Me (Lyrics) (1).mp3",
        "art": "santa tell me.jpg"
    },
    {
        "title": "Last Christmas",
        "artist": "Wham!",
        "song": "Wham! - Last Christmas (Lyrics).mp3",
        "art": "last christmas.jpg"
    },
    {
        "title": "All I Want For Christmas Is You",
        "artist": "Mariah Carey",
        "song": "Mariah Carey - All I Want For Christmas Is You (Lyrics).mp3",
        "art": "all i want for christmas is you.jpg"
    },
    {
        "title": "Jingle Bell Rock",
        "artist": "Bobby Helms",
        "song": "Bobby Helms - Jingle Bell Rock (Lyrics).mp3",
        "art": "jingle bell rock.jpg"
    },
    {
        "title": "Santa Claus Is Coming To Town",
        "artist": "Mariah Carey",
        "song": "Mariah Carey - Santa Claus Is Coming To Town ( Lyrics Video ).mp3",
        "art": "Santa Claus Is Coming to Town.jpg"
    }
]

def Music_1():
    im = Image.open("santa tell me.jpg")
    im.show()
    pygame.init()
    pygame.mixer.music.load("Ariana Grande - Santa Tell Me (Lyrics) (1).mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
        break

def Music_2():
    im = Image.open("last christmas.jpg")
    im.show()
    pygame.init()
    pygame.mixer.music.load("Wham! - Last Christmas (Lyrics).mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
        break

def Music_3():
    im = Image.open("all i want for christmas is you.jpg")
    im.show()
    pygame.init()
    pygame.mixer.music.load("Mariah Carey - All I Want For Christmas Is You (Lyrics).mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
        break

def Music_4():
    im = Image.open("jingle bell rock.jpg")
    im.show()
    pygame.init()
    pygame.mixer.music.load("Bobby Helms - Jingle Bell Rock (Lyrics).mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
        break

def Music_5():
    im = Image.open("Santa Claus Is Coming to Town.jpg")
    im.show()
    pygame.init()
    pygame.mixer.music.load("Mariah Carey - Santa Claus Is Coming To Town ( Lyrics Video ).mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
        break

def Pause(): 
    pygame.mixer.music.pause()

def Unpause():
    pygame.mixer.music.unpause()

window = tk.Tk()
window.title("Music Player")
window.geometry("850x300")

button1 = tk.Button(window, text="Santa Tell Me", command=Music_1)
button1.pack(side="left")
button2 = tk.Button(window, text="Last Chisrtmas", command=Music_2)
button2.pack(side="left")
button3 = tk.Button(window, text="All I Want For Christmas Is You", command=Music_3)
button3.pack(side="left")
button4 = tk.Button(window, text="Jingle Bell Rock", command=Music_4)
button4.pack(side="left")
button5 = tk.Button(window, text="Santa Claus Is Coming To Town", command=Music_5)
button5.pack(side="left")
button6 = tk.Button(window, text="Pause", command=Pause)
button6.pack(side="left")
button7 = tk.Button(window, text="Unpause", command=Unpause)
button7.pack(side="left")
window.mainloop()

#load one song
#play one song
#change and play song 
#connect 6 and 7
#short image
#make a dictionary
#song mp3 art png 


