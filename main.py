from logger import log_state, log_event
from constants import *
import pygame
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
	pygame.init()

	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	
	clock = pygame.time.Clock()
	dt = 0
	player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	asteroids = pygame.sprite.Group()
	shots = pygame.sprite.Group()	

	Shot.containers = (shots, updatable, drawable)
	Player.containers = (updatable, drawable)
	Asteroid.containers = (asteroids, updatable, drawable)
	AsteroidField.containers = (updatable)
	player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

	asteroid = AsteroidField()

	while True:
		log_state()

		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return

		screen.fill("black")

		for obj in drawable:
			obj.draw(screen)

		dt = clock.tick(60) / 1000
		updatable.update(dt)

		for asteroid in asteroids:
			if player.is_colliding_with(asteroid):
				log_event("player_hit")
				print("Game over!")
				exit()
			for shot in shots:
				if shot.is_colliding_with(asteroid):
					log_event("asteroid_shot")
					shot.kill()
					asteroid.split()

		pygame.display.flip()

if __name__ == "__main__":
    main()
