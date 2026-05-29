from constants import *
from circleshape import *

class Player(CircleShape):
  def __init__(self, x, y):
    super().__init__(x, y, PLAYER_RADIUS)
    self.rotation = 0
    pass

  # in the Player class
  def triangle(self) -> list[pygame.Vector2]:
    forward = pygame.Vector2(0, 1).rotate(self.rotation)
    right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
    a = self.position + forward * self.radius
    b = self.position - forward * self.radius - right
    c = self.position - forward * self.radius + right
    return [a, b, c]
  
  def draw(self, Screen: pygame.Surface) -> None:
    pygame.draw.polygon(Screen, "white", self.triangle(), LINE_WIDTH)
    pass

  def rotate(self, DeltaTime):
    self.rotation += PLAYER_TURN_SPEED * DeltaTime
    pass
    
  def update(self, dt: float) -> None:
    keys = pygame.key.get_pressed()

    if keys[pygame.K_a]:
      self.rotate(-dt)

    if keys[pygame.K_d]:
      self.rotate(dt)

    if keys[pygame.K_w]:
      self.move(dt)

    if keys[pygame.K_s]:
      self.move(-dt)

    pass

  def move(self, DeltaTime):
    unit_vector = pygame.Vector2(0, 1)
    rotated_vector = unit_vector.rotate(self.rotation)
    rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * DeltaTime
    self.position += rotated_with_speed_vector    
    pass
  pass