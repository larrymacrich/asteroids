from types import new_class

import pygame
import constants
from logger import log_state

def main():
    SCREEN_WIDTH = constants.SCREEN_WIDTH
    SCREEN_HEIGHT= constants.SCREEN_HEIGHT
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
    # Init objecta
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clk = pygame.time.Clock()
    dt = 0.0
    # Start game loop
    while True:
        # Log game
        log_state()
        # 1. Handle events (like clicking the X)
        for event in pygame.event.get():
              if event.type == pygame.QUIT:
                return
         # 2. Draw things
        screen.fill("black")
        pygame.display.flip()         
        # 3. Control the speed : restrict game to 60fps
        dt = clk.tick(60) / 1000
        
if __name__ == "__main__":
    main()
