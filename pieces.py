import pygame

class Piece:

    def __init__(self, color, image, chess_game, name=None):
        self.image = image
        self.name = name
        self.color = color

        self.screen = chess_game.screen
        self.locations = []

    def blitme(self):
        for location in self.locations:
            self.screen.blit(self.image,location)