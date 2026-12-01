import pygame
import random

SCREEN_WIDTH,SCREEN_HIEGHT = 500,400
MOVEMENT_SPEED = 5
FONT_SIZE = 72
x_food = random.randint(50,500)
y_food = random.randint(190,390)

pygame.init()
background_image = pygame.transform.scale(pygame.image.load("/Users/swapnalipingale/Desktop/Python/Screenshot 2026-12-01 at 9.35.40 PM.png"),(SCREEN_WIDTH,SCREEN_HIEGHT))
food_image = pygame.transform.scale(pygame.image.load("/Users/swapnalipingale/Desktop/Python/Screenshot 2026-12-01 at 9.37.58 PM.png"),(150,132))
font = pygame.font.SysFont("Times New Roman",FONT_SIZE)

class Sprite(pygame.sprite.Sprite):
    def __init__ (self, color,hieght,width):
        super().__init__()
        self.image = pygame.Surface([width,hieght])
        self.image.fill(
            pygame.Color('dodgerblue'))
        pygame.draw.rect(self.image,color,pygame.Rect(0,0,width,hieght))
        self.rect = self.image.get_rect()

    def move(self,x_change,y_change):
        self.rect.x = max(min(self.rect.x + x_change,SCREEN_WIDTH - self.rect.width),0)
        self.rect.y = max(min(self.rect.y + y_change,SCREEN_HIEGHT - self.rect.height),0)

screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HIEGHT))
pygame.display.set_caption("Dog is hungry :<")
all_sprites = pygame.sprite.Group()

sprite1 = Sprite(pygame.Color('white'),50,60)
sprite1.rect.x, sprite1.rect.y = random.randint(0,SCREEN_WIDTH - sprite1.rect.width),random.randint(0,SCREEN_HIEGHT - sprite1.rect.height)
all_sprites.add(sprite1)

sprite2 = Sprite(pygame.Color('chocolate4'),20,30)
sprite2.rect.x, sprite2.rect.y = x_food,y_food
all_sprites.add(sprite2)

running, won =  True,False
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_x):

            running = False

    if not won:
        keys = pygame.key.get_pressed()
        x_change = (int(keys[pygame.K_RIGHT]) - int(keys[pygame.K_LEFT])) * MOVEMENT_SPEED
        y_change = (int(keys[pygame.K_DOWN]) - int(keys[pygame.K_UP])) * MOVEMENT_SPEED
        sprite1.move(x_change, y_change)

        if sprite1.rect.colliderect(sprite2.rect):
            all_sprites.remove(sprite2)
            won = True
    
    screen.blit(background_image,(0,0))
    screen.blit(food_image,(x_food,y_food))
    all_sprites.draw(screen)

    if won:

        win_text = font.render("Dog ate the food!", True, pygame.Color('white'))

        screen.blit(win_text, ((SCREEN_WIDTH - win_text.get_width()) // 2,

        (SCREEN_HIEGHT - win_text.get_height()) // 2))

    pygame.display.flip()

    clock.tick(270)

pygame.quit()
