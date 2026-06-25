from random import uniform

from circleshape import CircleShape
import pygame
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    
    def draw(self, screen: pygame.surface) -> None:
        pygame.draw.circle(
            screen,
            "white",
            self.position,
            self.radius,
            LINE_WIDTH
        )
    
    def update(self, dt) -> None:
        self.position += self.velocity * dt
    
    def split(self) -> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        rnd_angle = uniform(20,50)
        rnd_velocity1 = self.velocity.rotate(rnd_angle)
        rnd_velocity2 = self.velocity.rotate(-rnd_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        Asteroid1 = Asteroid(self.position[0],self.position[1], new_radius)
        Asteroid2 = Asteroid(self.position[0],self.position[1], new_radius)
        Asteroid1.velocity = rnd_velocity1 * 1.2
        Asteroid2.velocity = rnd_velocity2 * 1.2
        