from circleshape import CircleShape
import constants
import pygame

class  Player(CircleShape):
    def __init__(self, x: float, y: float):
        super().__init__(x, y, constants.PLAYER_RADIUS)
        self.rotation: int = 0
    
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen: pygame.surface) -> None:
        return pygame.draw.polygon(
            screen,
            "white",
            self.triangle(),
            constants.LINE_WIDTH
        )
    
    def rotate(self, dt: float) -> None:
        self.rotation += constants.PLAYER_TURN_SPEED * dt
    
    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_w]:
            self.move(dt)
    
    def move(self, dt: float):
        unit_vector = pygame.Vector2(0,1)
        rotate_vector =  unit_vector.rotate(self.rotation)
        move_vector = rotate_vector * constants.PLAYER_SPEED * dt
        self.position += move_vector