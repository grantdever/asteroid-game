from circleshape import CircleShape
import constants
import pygame
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.color = 'white'

    def draw (self, screen):
        pygame.draw.circle(screen, self.color, self.position, self.radius)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self, dt):
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return
        else:
            random_angle = random.uniform(20,50)
            new_vector = self.velocity.rotate(random_angle)
            new_vector_two = self.velocity.rotate(-random_angle)
            new_asteroid_radius = self.radius - constants.ASTEROID_MIN_RADIUS
            new_asteroid_one = Asteroid(self.position.x, self.position.y, new_asteroid_radius)
            new_asteroid_one.velocity = new_vector * 1.2
            new_asteroid_two = Asteroid(self.position.x, self.position.y, new_asteroid_radius)
            new_asteroid_two.velocity = new_vector_two * 1.2
