import pygame
import circleshape
from constants import SHOT_RADIUS

class Shot(circleshape.CircleShape):
    def __init__(self, x, y, velocity):
        super().__init__(x, y, radius=SHOT_RADIUS)
        self.velocity = velocity
        
    def draw(self, screen):
        pygame.draw.circle(screen, "red", self.position, self.radius)

    def update(self, dt):
        self.position += self.velocity * dt