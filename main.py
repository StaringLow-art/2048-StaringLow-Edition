"""
Auteur              :   StaringLow-art
Projet              :   2048 - StaringLow Edition
Date de création    :   03.12.2026
Version             :   0.1
Description         :   Ce code est une reprise d'un projet que j'avais réalisé au cours de mon apprentissage. Le projet n'étant pas fini, j'ai décidé de le reprendre et de l'améliorer.
                        Le jeu reprend les principes du jeu 2048. Refais à ma façon.
"""

# Import
from tkinter import *
import random
import copy

# Configuration de la fenêtre de jeu
root = Tk()
root.geometry("400x500")
root.resizable(False, False)
root.title('2048 - StaringLow Edition')
root.iconbitmap('Sources/Images/low_size_logo.ico')
root.config(bg="#AA00FF")

# Boucle principale de la fenêtre de jeu
root.mainloop()
