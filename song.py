from PIL import Image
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
    }
]

def load_and_play(index):
    album = playlist[index]
    print(f"\nNow Playing: {album['title']} by {album['artist']}")

    pygame.mixer.music.load(album['song'])
    pygame.mixer.music.play()
load_and_play()
    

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
#connect 6 and 7
#short image
#make a dictionary
#song mp3 art png 