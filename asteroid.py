import pygame, random
from logger import log_event
from constants import *
from circleshape import CircleShape

class Asteroid(CircleShape):
  def __init__(self, x: float, y: float, radius: float) -> None:
    super().__init__(x, y, radius)

  def draw(self, Surface):
    pygame.draw.circle(Surface, "white", self.position, self.radius, LINE_WIDTH)

  def update(self, DeltaTime: float):
    self.position += (self.velocity * DeltaTime)

  def split(self):
    self.kill()

    if self.radius > ASTEROID_MIN_RADIUS:
      log_event("asteroid_split")
      random_angle = random.uniform(20.0, 50.0)
      split_asteroid_one = Asteroid(self.position.x, self.position.y, self.radius - ASTEROID_MIN_RADIUS)
      split_asteroid_one.velocity = self.velocity.rotate(random_angle) * 1.2
      split_asteroid_two = Asteroid(self.position.x, self.position.y, self.radius - ASTEROID_MIN_RADIUS)
      split_asteroid_two.velocity = self.velocity.rotate(-random_angle) * 1.2
