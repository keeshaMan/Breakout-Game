import pygame
from Gpaddle import Paddle
from ball import Ball
from brick import Brick
from random import randint

pygame.init()

WHITE = (255,255,255)
DARKBLUE = (36,90,190)
LIGHTBLUE = (0,176,240)
RED = (255,0,0)
ORANGE = (255,100,0)
YELLOW = (255,255,0)

score = 0
lives = 3
size = (800, 600)
screen = pygame.display.set_mode(size)
pygame.display.set_caption("Breakout")

all_sprites_list = pygame.sprite.Group()
brick_list = pygame.sprite.Group()

paddle = Paddle(LIGHTBLUE, 100, 10)
paddle.rect.x = 350
paddle.rect.y = 560

ball = Ball(WHITE,10,10)
ball.rect.x =345
ball.rect.y= 195

all_sprites_list.add(paddle)
all_sprites_list.add(ball)

brick_width = 75
brick_height = 20
brick_colors = [RED, ORANGE, YELLOW, LIGHTBLUE]

for row in range(4):
    for col in range(10):
        brick = Brick(brick_colors[row % len(brick_colors)], brick_width, brick_height)
        brick.rect.x = 5 + col * (brick_width + 5)
        brick.rect.y = 50 + row * (brick_height + 5)
        all_sprites_list.add(brick)
        brick_list.add(brick)

carryOn= True

clock = pygame.time.Clock()

#Main loop

while carryOn:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            carryOn = False
    
    keys= pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        paddle.moveLeft(5)
    if keys[pygame.K_RIGHT]:
        paddle.moveRight(5)    
    # Game logic
    all_sprites_list.update()
    
    if ball.rect.x >= 790:
        ball.velocity[0] = -ball.velocity[0]    
         
    if ball.rect.x <= 0:
        ball.velocity[0] = -ball.velocity[0]
        
    if ball.rect.y >= 590:
        lives -= 1
        if lives > 0:
            ball.rect.x = 345
            ball.rect.y = 195
            ball.velocity = [randint(4,8), randint(-8, 8)]
        else:
            carryOn = False    
           
    if ball.rect.y <= 40:
        ball.velocity[1] = -ball.velocity[1]   
        
    if pygame.sprite.collide_mask(ball,paddle):
        ball.rect.x -= ball.velocity[0]
        ball.rect.y -= ball.velocity[1]  
        ball.bounce()  
        
    brick_hit_list = pygame.sprite.spritecollide(ball, brick_list, True)
    for brick in brick_hit_list:
        score += 10
        ball.velocity[1] = -ball.velocity[1]       
    
    #Drawing code
    screen.fill(DARKBLUE)
    pygame.draw.line(screen, WHITE, [0, 38], [800, 38], 2)
    #initialise the screen as dark blue
    
     
    
    #display the score and number of lives at the top of the screen 
    font = pygame.font.Font(None, 34)
    text= font.render("Score: " + str(score),1,WHITE)
    screen.blit(text,(20,10))
    text = font.render("Lives: " + str(lives),1, WHITE)
    screen.blit(text, (650,10))
    
    all_sprites_list.draw(screen) 
    
    pygame.display.flip()
    clock.tick(60)
    
pygame.quit()    