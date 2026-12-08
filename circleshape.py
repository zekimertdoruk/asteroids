import pygame
from constants import *

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, x: float, y: float, radius: float) -> None:
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.position: pygame.Vector2 = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen: pygame.Surface) -> None:
        # must override
        pass

    def update(self, dt: float) -> None:
        # must override
        pass

    def screen_warp(self) -> None:
        if self.position.x < -self.radius:
            self.position = pygame.Vector2(SCREEN_WIDTH,self.position.y)
        elif self.position.y < -self.radius:
            self.position = pygame.Vector2(self.position.x,SCREEN_HEIGHT)
        elif self.position.x > SCREEN_WIDTH + self.radius:
            self.position = pygame.Vector2(0,self.position.y)
        elif self.position.y > SCREEN_HEIGHT + self.radius:
            self.position = pygame.Vector2(self.position.x,0)

    def collides_with(self, other: "CircleShape") -> bool:
        distance = self.position.distance_to(other.position)
        return self.radius + other.radius >= distance