from types import new_class

import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import log_event
from shot import Shot 

import sys
def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
    # Initiate objects
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clk = pygame.time.Clock()
    dt = 0.0
    
    updatable  = pygame.sprite.Group()
    drawable  = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
 
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    player = Player( SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    asteriodfield = AsteroidField()
    
    
    # Start game loop
    while True:
        # Log game
        log_state()

        # 1. Handle events (like clicking the X)
        for event in pygame.event.get():
              if event.type == pygame.QUIT:
                return
              updatable.update(dt)
              for asteroid in asteroids:
                if asteroid.collides_with(player):
                    log_event("player_hit")
                    print("Game over!")
                    sys.exit()
                for shot in shots:
                    if shot.collides_with(asteroid):
                        log_event("asteroid_shot")
                        shot.kill()
                        asteroid.split()

        # 2. Draw things
        screen.fill("black")
        for draw_player in drawable:
            draw_player.draw(screen)
        pygame.display.flip()       
        
        # 3. Control the speed : restrict game to 60fps
        dt = clk.tick(60) / 1000

if __name__ == "__main__":
    main()
