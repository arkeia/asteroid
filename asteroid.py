import random

import pygame

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        angle = random.uniform(20, 50)
        first_asteroid_velocity = self.velocity.rotate(angle).copy()
        second_asteroid_velocity = self.velocity.rotate(-angle).copy()
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        first_asteroid = Asteroid(0, 0, new_radius)
        first_asteroid.position = self.position.copy()
        first_asteroid.velocity = first_asteroid_velocity
        first_asteroid.velocity.scale_to_length(self.velocity.magnitude() * 1.2)
        second_asteroid = Asteroid(0, 0, new_radius)
        second_asteroid.position = self.position.copy()
        second_asteroid.velocity = second_asteroid_velocity
        second_asteroid.velocity.scale_to_length(self.velocity.magnitude() * 1.2)
