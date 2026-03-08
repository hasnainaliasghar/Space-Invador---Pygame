import pygame, random
from pygame import mixer
from spaceship import Spaceship
from alien import Aliens
from alien_bullets import AlienBullets
from resource_paths import resource_path
from explosion import Explosion
from pygame.locals import *


pygame.init()
#setting mixer
mixer.init()

explosion1_fx = pygame.mixer.Sound(resource_path("assets/explosion.wav"))
explosion1_fx.set_volume(0.25)

explosion2_fx = pygame.mixer.Sound(resource_path("assets/explosion2.wav"))
explosion2_fx.set_volume(0.25)

laser_fx = pygame.mixer.Sound(resource_path("assets/laser.wav"))
laser_fx.set_volume(0.25)

#fonts set

font30 = pygame.font.SysFont("lucidaconsole", 30)
font40 = pygame.font.SysFont("lucidaconsole", 40)
font20 = pygame.font.SysFont("lucidaconsole", 20)

#colors
white = (255,255,255)

#setting max fps
clock = pygame.time.Clock()
fps = 60

#set Screen
width = 600
height = 725
pygame.display.set_icon(pygame.image.load(resource_path("assets/icons8-universe-64.png")))
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Galaxy Invaders")


#set Background
background = pygame.image.load(resource_path("assets/bg.jpg"))
image = pygame.transform.scale(background, (width, height))

#game variables
rows = 5
cols = 5
alien_cooldown = 1000
last_alien_shot = pygame.time.get_ticks()
countdown = 3
last_count = pygame.time.get_ticks()

#Game_over 0 means no effect
game_over = 0


def set_background():
    screen.blit(image,(0,0))


#create sprite group
spaceship_group = pygame.sprite.Group()
bullet_group = pygame.sprite.Group()
alien_group = pygame.sprite.Group()
alien_bullet_group = pygame.sprite.Group()
explosion_group = pygame.sprite.Group()

#create player
spaceships = Spaceship(int(width/2),height-100,100)
spaceship_group.add(spaceships)


#Draw text
def draw_text(text, font, text_col, x, y):
    img = font.render(text, True, text_col)
    screen.blit(img, (x, y))

# instances function
def create_aliens():
    for row in range(rows):
        for col in range(cols):
            alien = Aliens(100 + col * 100, 100 + row * 70)
            alien_group.add(alien)


create_aliens()



#loop
run = True

#Main Game Start
while run:

    clock.tick(fps)
    set_background()

    if countdown == 0:
        #Create Random Alien Bullets

        time_now = pygame.time.get_ticks()
        #shoot
        if time_now - last_alien_shot > alien_cooldown and len(alien_bullet_group) < 5 and len(alien_group) > 0:
            attaking_alien = random.choice(alien_group.sprites())
            alien_bullet = AlienBullets(attaking_alien.rect.centerx,attaking_alien.rect.bottom)
            alien_bullet_group.add(alien_bullet)
            last_alien_shot = time_now

        #check if all aliens are killed
        if len(alien_group) == 0:
            game_over = 1

        #move spaceship
        if game_over == 0:
            spaceship_group.update(screen, bullet_group, explosion_group,laser_fx,explosion2_fx)
            if spaceships.health_remaining <= 0:
                game_over = -1

            #update sprite group
            bullet_group.update(alien_group,explosion_group,explosion1_fx)
            alien_group.update()
            alien_bullet_group.update(spaceship_group,explosion_group,explosion1_fx)
        else:
            if game_over == -1:
                draw_text("GAME OVER", font40, white, int(width / 2 - 110), int(height / 2 + 50))
                draw_text("Press R to Restart", font20, white, int(width / 2 - 110), int(height / 2 + 100))
            if game_over == 1:
                draw_text("YOU WON!", font40, white, int(width / 2 - 110), int(height / 2 + 50))
                draw_text("Press R to Restart", font20, white, int(width / 2 - 110), int(height / 2 + 100))
    if countdown > 0:
        draw_text("GET READY!", font40,white,int(width/2 - 110),int(height/2 + 50))
        draw_text(str(countdown), font30, white, int(width / 2 - 10), int(height / 2 + 100))

        count_timer = pygame.time.get_ticks()

        if count_timer - last_count> 1000:
            countdown -= 1
            last_count = count_timer



    #update explosion group
    explosion_group.update()

    #draw sprite groups
    spaceship_group.draw(screen)
    bullet_group.draw(screen)
    alien_group.draw(screen)
    alien_bullet_group.draw(screen)
    explosion_group.draw(screen)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if game_over:
            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_r:
                    # restart game
                    game_over = 0

                    spaceship_group.empty()
                    alien_group.empty()
                    bullet_group.empty()
                    alien_bullet_group.empty()
                    explosion_group.empty()

                    spaceships = Spaceship(int(width / 2), height - 100, 100)
                    spaceship_group.add(spaceships)

                    create_aliens()

    # update screen
    pygame.display.update()



pygame.quit()



