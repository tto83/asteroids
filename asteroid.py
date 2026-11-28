import pygame, random
from circleshape import CircleShape
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):

    def __init__(self, x: float, y: float, radius: float):
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += (self.velocity * dt)

    def split(self) -> None:
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        log_event("asteroid_split")
        rand_angle = random.uniform(20, 50)
        new_vect = self.velocity.rotate(rand_angle)
        new_vect_neg = self.velocity.rotate(rand_angle * -1)
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        ast_1 = Asteroid(self.position.x, self.position.y, new_radius)
        ast_1.velocity = new_vect * 1.2
        
        ast_2 = Asteroid(self.position.x, self.position.y, new_radius)
        ast_2.velocity = new_vect_neg * 1.2