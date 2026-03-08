import pygame
from bullet import Bullet
from explosion import Explosion
from pygame import mixer
from resource_paths import resource_path

red = (255,0,0)
green = (0,255,0)

class Spaceship(pygame.sprite.Sprite,):
    def __init__(self,x,y,health):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load(resource_path('assets/spaceship.png'))
        self.image = pygame.transform.scale(self.image,(100,100))
        self.rect = self.image.get_rect()
        self.rect.center = [ x , y ]
        self.health_start = health
        self.health_remaining= health
        self.last_shot = pygame.time.get_ticks()

    def update(self,screen,bullet_group,explosion_group,laser_fx,explosion2_fx):

        #set movement speed
        speed = 8
        cooldown = 500
        game_over = 0

        #get key pressed
        key = pygame.key.get_pressed()
        if key[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= speed

        if key[pygame.K_RIGHT] and self.rect.right < 600:
            self.rect.x += speed


        #record Current Time

        time_now = pygame.time.get_ticks()
        #shoot
        if key[pygame.K_SPACE] and time_now - self.last_shot > cooldown:
            laser_fx.play()
            bullet = Bullet(self.rect.centerx,self.rect.top)
            bullet_group.add(bullet)
            self.last_shot = time_now

        #update Mask
        self.mask = pygame.mask.from_surface(self.image)

        #draw health Bar
        pygame.draw.rect(screen,red,(self.rect.x,(self.rect.bottom + 10),self.rect.width,15))
        if self.health_remaining > 0:
            pygame.draw.rect(screen, green, (self.rect.x, (self.rect.bottom + 10), int(self.rect.width * (self.health_remaining/self.health_start)), 15))

        elif self.health_remaining <= 0:
            explosion = Explosion(self.rect.centerx, self.rect.centery, 3)
            explosion_group.add(explosion)
            explosion2_fx.play()
            self.kill()
            game_over = -1

        return game_over
