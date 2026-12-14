from PIL import Image
import tkinter as tk
import pygame


pygame.init()
pygame.mixer.music.load("Wham_-_Last_Christmas_Lyrics.mp3")
pygame.mixer.music.play()
while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(10)

window = tk.Tk()
window.geometry("300x200")

tk.Label(window, text="Top", bg="lightblue").pack(fill="x")
tk.Label(window, text="Middle", bg="lightgreen").pack(fill="both", expand=True)
tk.Label(window, text="Bottom", bg="lightpink").pack(fill="x")

window.mainloop()





#load one song
#play one song
#change and play song 
#connect 5 and 7
#short image
#make a dictionary
#song mp3 art png 