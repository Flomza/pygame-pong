import pygame
from random import randint

# start pygame
pygame.init()

# make a window
screen = pygame.display.set_mode((640, 640))
pygame.display.set_caption("Pygame Pong")
# loop until the user clicks X
running = True

squareProfile = pygame.image.load('assets/LockSquaresPFP.webp')
squareProfile = pygame.transform.scale(squareProfile, (120, 120))

clock = pygame.time.Clock()
deltaTime = 0.1
X = 50
Y = 50
leftPaddleY  = 250
rightPaddleY = 250
ballPosX = 450
ballPosY = 450
ballSpeed = 25
direction = 1
ballSpeedX = ballSpeed * randint(-10, 10)
ballSpeedY = ballSpeed * randint(-10, 10)
while ballSpeedX == 0 and ballSpeedY == 0:
    ballSpeedX = randint(-10, 10)
    ballSpeedY = randint(-10, 10)
paddleSpeed = 250

while running:
#     check events
    keys = pygame.key.get_pressed()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    if keys[pygame.K_w] and not keys[pygame.K_s]:
        print("w pressed")
        leftPaddleY -= paddleSpeed * deltaTime
    if keys[pygame.K_s] and not keys[pygame.K_w]:
        print("s pressed")
        leftPaddleY += paddleSpeed * deltaTime
    if keys[pygame.K_UP] and not keys[pygame.K_DOWN]:
        print("UP arrow pressed")
        rightPaddleY -= paddleSpeed * deltaTime
    if keys[pygame.K_DOWN] and not keys[pygame.K_UP]:
        print("DOWN arrow pressed")
        rightPaddleY += paddleSpeed * deltaTime
#     fill the screen with a color
    screen.fill((37, 30, 94))
    screen.blit(squareProfile, (X, Y))
    # paddles
    pygame.draw.rect(screen, "white", (10, leftPaddleY, 10, 50))
    pygame.draw.rect(screen, "white", (620, rightPaddleY, 10, 50))
    pygame.draw.circle(screen, "red", (ballPosX, ballPosY), 5)
    ballPosX += ballSpeedX * deltaTime
    ballPosY += ballSpeedY * deltaTime
    if ballPosX <= 20 or ballPosX >= 620 or ballPosY <= 20 or ballPosY >= 620:
        direction *= -1
        ballSpeedX = ballSpeed * randint(0, 10) * direction
        ballSpeedY = ballSpeed * randint(0, 10) * direction
        while ballSpeedX == 0 and ballSpeedY == 0:
            ballSpeedX = ballSpeed * randint(1, 10) * direction
            ballSpeedY = ballSpeed * randint(1, 10) * direction
#     update the display
    pygame.display.flip()

    deltaTime = clock.tick(60) / 1000
    deltaTime = max(0.001, min(0.1, deltaTime))
    
# quit pygame
pygame.quit()