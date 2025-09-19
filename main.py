import pygame
from constants import *
from circleshape import CircleShape
from asteroid import Asteroid
from asteroidfield import AsteroidField
from player import Player
from shot import Shot
from explosion import Explosion
import sys

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    updateables = pygame.sprite.Group()
    drawables = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updateables, drawables)
    Asteroid.containers = (updateables, drawables, asteroids)
    AsteroidField.containers = (updateables,)
    Shot.containers = (updateables, drawables, shots,)
    Explosion.containers = (updateables, drawables,)
    asteroid_field = AsteroidField()

    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    player = Player(x, y)
    running = True
    while running == True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        screen.fill((0, 0, 0))  # black screen
        updateables.update(dt)
        for shot in shots:
            print(shot.position)
        for drawable in drawables:
            drawable.draw(screen)
        for asteroid in asteroids:
            if asteroid.collide_check(player):
                sys.exit('Game Over!')
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collide_check(shot):
                    asteroid.split(dt)
                    if asteroid.radius <= ASTEROID_MIN_RADIUS:
                        Explosion(asteroid.position.x, asteroid.position.y, 5)
        pygame.display.flip()   # update display
        dt = clock.tick(60) / 1000.0

if __name__ == "__main__":
        main()
