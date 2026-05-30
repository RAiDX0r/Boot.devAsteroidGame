import pygame, sys
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
  print("Starting Asteroids with pygame version: " + pygame.version.ver)
  print(f"Screen width: {SCREEN_WIDTH}")
  print(f"Screen height: {SCREEN_HEIGHT}")

  pygame.init()
  screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
  GameClock = pygame.time.Clock()
  dt = 0.0
  PlayerObject = None
  FieldOfAsteroids = None
  updatable = pygame.sprite.Group()
  drawable = pygame.sprite.Group()
  asteroids = pygame.sprite.Group()
  shots = pygame.sprite.Group()

  # Must be before Player & Asteroid objects are instantiated
  Player.containers = (updatable, drawable)
  Asteroid.containers = (asteroids, updatable, drawable)
  AsteroidField.containers = (updatable)
  Shot.containers = (shots, updatable, drawable)
  
  PlayerObject = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
  FieldOfAsteroids = AsteroidField()

  # Game Loop
  while True:
    log_state()
    
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        return

    screen.fill("black")
    updatable.update(dt)

    # Check player & shot collision
    for Rock in asteroids:
      if PlayerObject.collides_with(Rock) == True:
        log_event("player_hit")
        print("Game over!")
        sys.exit()
      
      for Bullet in shots:
        if Bullet.collides_with(Rock) == True:
          log_event("asteroid_shot")
          Bullet.kill()
          Rock.split()

    for DrawableObject in drawable:
      DrawableObject.draw(screen)

    pygame.display.flip()

    dt = GameClock.tick(60) / 1000

if __name__ == "__main__":
  main()
