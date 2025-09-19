from circleshape import CircleShape
import pygame
import constants

class Explosion(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.color = (255, 255, 255)
        self.radius = 5
        self.max_radius = 50
        self.lifetime = 1
        self.growth_rate = (self.max_radius - self.radius) / self.lifetime
        self.alpha = 255
        self.fade_rate = self.alpha / self.lifetime



    def draw (self, screen):
        diameter = self.radius * 2
        temp_surface = pygame.Surface((diameter, diameter), pygame.SRCALPHA)
        color = (self.color[0], self.color[1], self.color[2], self.alpha)
        pygame.draw.circle(temp_surface, color, (self.radius, self.radius), self.radius)
        screen.blit(temp_surface, (self.position.x - self.radius, self.position.y - self.radius))


    def update(self,dt):
        self.radius += self.growth_rate * dt
        self.alpha -= self.fade_rate * dt
        if self.radius >= self.max_radius:
            self.kill()
        elif self.lifetime <= 0:
            self.kill()
        self.lifetime -= dt
