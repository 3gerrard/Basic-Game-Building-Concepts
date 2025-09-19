import pygame
pygame.init()
import random
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("color changing")
sprite_size=50
sprite_color=(255,0,0)
sprite_pos=[375,275]
speed=5
while True:
    screen.fill((0,0,0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    keys=pygame.key.get_pressed()
    if keys[pygame.K_LEFT] :
        sprite_pos[0]-=speed
    if keys[pygame.K_RIGHT] :
        sprite_pos[0]+=speed
    if keys[pygame.K_UP] :
        sprite_pos[1]-=speed        
    if keys[pygame.K_DOWN] :
        sprite_pos[1]+=speed
    if sprite_pos[0]<0  or sprite_pos[0]>800-sprite_size:
        sprite_color=(random.randint(0,255),random.randint(0,255),random.randint(0,255))
    pygame.draw.rect(screen,sprite_color,(sprite_pos[0],sprite_pos[1],sprite_size,sprite_size))
    pygame.display.flip()
pygame.quit()