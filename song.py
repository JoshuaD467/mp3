from PIL import Image
import tkinter as tk
import pygame

choice = None
while True:
    choice = input("What song do you want to listen to? 1,2,: ")
    if choice == '1':
        size = (500,500)
        im = Image.open("artworks-J9QYLEzyGQZW2ZmW-kRG4KQ-t500x500.jpg")
        im.show(size)
        pygame.init()
        pygame.mixer.music.load("Wham_-_Last_Christmas_Lyrics.mp3")
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():          
            pygame.time.Clock().tick(10)
    if choice == '2':
        size = (1000,1000)
        im = Image.open("images.jpg")
        im.show(size)
        pygame.init()
        pygame.mixer.music.load("Ariana Grande - Santa Tell Me (Lyrics).mp3")
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():          
            pygame.time.Clock().tick(10)



#load one song
#play one song
#change and play song 
#connect 5 and 7
#short image
#make a dictionary
#song mp3 art png 