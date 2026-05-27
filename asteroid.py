import random
import pygame
import circleshape
from logger import log_event
from constants import ASTEROID_MIN_RADIUS

class Asteroid(circleshape.CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        log_event("asteroid_split")
        random_angle = random.uniform(20, 50)
        split_a = self.velocity.rotate(random_angle)
        split_b = self.velocity.rotate(-random_angle)
        new_asteroid_a = Asteroid(self.position.x, self.position.y, new_radius)
        new_asteroid_b = Asteroid(self.position.x, self.position.y, new_radius)
        new_asteroid_a.velocity = split_a * 1.2
        new_asteroid_b.velocity = split_b * 1.2
