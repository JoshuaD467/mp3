from PIL import Image
import tkinter as tk
import pygame

def play():
    pygame.init()
    pygame.mixer.music.load("Wham_-_Last_Christmas_Lyrics.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
play()