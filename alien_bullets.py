import pygame
from explosion import Explosion
from resource_paths import resource_path

class AlienBullets(pygame.sprite.Sprite):

    def __init__ (self,x,y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load(resource_path("assets/alien_bullet.png"))
        self.image  = pygame.transform.scale(self.image,(10,10))
        self.rect = self.image.get_rect()
        self.rect.center = [x,y]

    def update(self,spaceship_group,explosion_group,explosion1_fx):
        self.rect.y += 2
        if self.rect.top > 800:
            self.kill()

        hit =  pygame.sprite.spritecollide(self, spaceship_group, False,pygame.sprite.collide_mask)

        if hit:
            self.kill()

            for spaceship in hit:
                #reduce space ship health
                spaceship.health_remaining -= 20

            explosion = Explosion(self.rect.centerx, self.rect.centery, 1)
            explosion_group.add(explosion)
            explosion1_fx.play()