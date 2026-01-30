import pygame
import random

pygame.init()

(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))

S_width , S_height= 500,400

font = pygame.font.Font(None, 48)

speed=5

bg_image=pygame.transform.scale(pygame.image.load('bg_HW.png'),(S_width,S_height))

class Sprite(pygame.sprite.Sprite):

    def __init__(self,colour,width,height):
        super().__init__()
        self.image=pygame.Surface([width,height])
        self.image.fill(pygame.Color('blue'))
        pygame.draw.rect(self.image,colour,pygame.Rect(0,0,width,height))
        self.rect=self.image.get_rect()

    def move(self,x_change,y_change):
        self.rect.x=max(min(self.rect.x+x_change,S_width-self.rect.width),0)
        self.rect.y=max(min(self.rect.y+y_change,S_height-self.rect.height),0)

screen=pygame.display.set_mode((S_width , S_height))

pygame.display.set_caption('colour changing sprite :::how to play: collide with other rectangle to change colour.')

All_sprite=pygame.sprite.Group()

sprite1=Sprite(pygame.Color('black'),20,30)
sprite1.rect.x=random.randint(0,480)
sprite1.rect.y=random.randint(0,370)
All_sprite.add(sprite1)

sprite2=Sprite(pygame.Color('blue'),20,30)
sprite2.rect.x=random.randint(0,480)
sprite2.rect.y=random.randint(0,370)
All_sprite.add(sprite2)

i,won=True,False
clock=pygame.time.Clock()

while i:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            i=False

    if not won:
     keys=pygame.key.get_pressed()
     x_change=(keys[pygame.K_RIGHT]-keys[pygame.K_LEFT]) * speed
     y_change=(keys[pygame.K_DOWN]-keys[pygame.K_UP]) * speed
     sprite1.move(x_change,y_change)  

     if sprite1.rect.colliderect(sprite2.rect) and not won:
        
      color = (
        random.randint(0, 255),
        random.randint(0, 255),
        random.randint(0, 255)
      )
      sprite1.image.fill(color)
      won=True

    screen.blit(bg_image,(0,0))

    All_sprite.draw(screen)

    if won:
        win_text=font.render('YOU WIN!!!',True,pygame.Color('black'))
        screen.blit(win_text,((S_width-win_text.get_width())//2,(S_height-win_text.get_height())//2))
    
    pygame.display.flip()

    clock.tick(90)

pygame.quit()