import pygame
from constants import *
from circleshape import CircleShape

class Asteroid(CircleShape):
  def __init__(self, x: float, y: float, radius: float) -> None:
    super().__init__(x, y, radius)

  def draw(self, Surface):
    pygame.draw.circle(Surface, "white", self.position, self.radius, LINE_WIDTH)

  def update(self, DeltaTime: float):
    self.position += (self.velocity * DeltaTime)