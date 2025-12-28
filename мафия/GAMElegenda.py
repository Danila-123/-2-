import pygame
import sys


pygame.init()
screen_width, screen_height = 900, 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Algorithmika Game")
clock = pygame.time.Clock()

# Фоны
menu_bg = pygame.image.load("Winda.png").convert()
menu_bg = pygame.transform.smoothscale(menu_bg, (screen_width, screen_height))

start_img = pygame.image.load("START.png").convert_alpha()
exit_img  = pygame.image.load("EXIT.png").convert_alpha()

def scale_to_height(img, target_h):
    w, h = img.get_size()
    k = target_h / h
    return pygame.transform.smoothscale(img, (int(w * k), target_h))

BUTTON_H = 100  
start_img = scale_to_height(start_img, BUTTON_H)
exit_img  = scale_to_height(exit_img,  BUTTON_H)

start_rect = start_img.get_rect(center=(screen_width // 2, screen_height // 2 - 80))
exit_rect  = exit_img.get_rect(center=(screen_width // 2, screen_height // 2 + 80))

class GameSprite:
    def __init__(self,picture,x,y):
        self.image = pygame.transform.scale(pygame.image.load(picture), (100,120))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    
    def draw(self):
        screen.blit(self.image, (self.rect))
        
hero = GameSprite('./67f/1.png', 300,300)

class Player(GameSprite):
    def __init__(self,picture,x,y,speed):
        super().__init__(picture, x, y)
        self.speed = speed
        self.rotation = 0

hero = Player('./67f/1.png', 300,380,3)

for event in pygame.event.get():
    if event.type == pygame.KEYDOWN and event.key == pygame.K_RIGHT:
        hero.rotation = 2
    if event.type == pygame.KEYDOWN and event.key == pygame.K_LEFT:
        hero.rotation = 3

def animate(self):
    if self.rotation == 2:
        self.rect.x += self.speed

state = "menu"  

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if state == "menu" and event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if start_rect.collidepoint(event.pos):
                state = "bg"
            elif exit_rect.collidepoint(event.pos):
                running = False

        if state == "bg" and event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            state = "menu" 

    if state == "menu":
        screen.blit(menu_bg, (0, 0))
        screen.blit(start_img, start_rect)
        screen.blit(exit_img,  exit_rect)
    else:          
        screen.blit(game_bg, (0, 0))
        hero.draw()
        hero.animate()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()