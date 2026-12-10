from PIL import Image
import tkinter as tk
import pygame

def play():

    pygame.init()
    pygame.mixer.music.load("jingle_bells.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)