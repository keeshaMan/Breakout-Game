import pygame
from random import randint

WHITE = (255,255,255)
DARKBLUE = (36,90,190)
LIGHTBLUE = (0,176,240)
RED = (255,0,0)
ORANGE = (255,100,0)
YELLOW = (255,255,0)
BLACK = (0,0,0)


class Ball(pygame.sprite.Sprite):
    def __init__(self, color, width, height):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(BLACK)
        self.image.set_colorkey(BLACK)
        
        pygame.draw.rect(self.image, color, [0, 0, width, height])
        self.velocity = [randint(4, 8), randint(-8, 8)]
        self.rect = self.image.get_rect()
        
    def update(self):
        self.rect.x +=self.velocity[0]
        self.rect.y +=self.velocity[1]
        
    def bounce(self):
        self.velocity[1] = -self.velocity[1]    
        self.velocity[0] += randint(-1, 1)
        if abs(self.velocity[0]) < 4:
            self.velocity[0] = 4 if self.velocity[0] >= 0 else -4
        