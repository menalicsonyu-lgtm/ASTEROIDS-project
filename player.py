import pygame
import circleshape
from shot import Shot
from constants import (
    PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED,
    PLAYER_SPEED, PLAYER_SHOOT_SPEED
)

class Player(circleshape.CircleShape):
    rotation = 0.0
    velocity = (0.0, 0.0)

    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.x = x
        self.y = y
        self.rotation = 0.0
        
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = pygame.Vector2(self.x, self.y) + forward * self.radius
        b = pygame.Vector2(self.x, self.y) - forward * self.radius - right
        c = pygame.Vector2(self.x, self.y) - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def rotate(self, direction, dt):
        self.rotation += direction * PLAYER_TURN_SPEED * dt

    def shoot(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        shot_velocity = forward * PLAYER_SHOOT_SPEED
        return Shot(self.x, self.y, shot_velocity)

    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.x += forward.x * PLAYER_SPEED * dt
        self.y += forward.y * PLAYER_SPEED * dt

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

        if keys[pygame.K_a]:
            self.rotate(-1, dt)
        if keys[pygame.K_d]:
            self.rotate(1, dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            shot = self.shoot()
            
