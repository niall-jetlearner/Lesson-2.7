import pygame
import sys

pygame.init()

WIDTH = 600
HEIGHT = 600

display_surface = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Birthday Greeting Card")


img1 = pygame.image.load("cupcake.jpg")
image1 = pygame.transform.scale(img1, (WIDTH, HEIGHT))

img2 = pygame.image.load("cake.jpg")
image2 = pygame.transform.scale(img2, (WIDTH, HEIGHT))

img3 = pygame.image.load("background.jpg")
image3 = pygame.transform.scale(img3, (WIDTH, HEIGHT))


font_big = pygame.font.SysFont("Times New Roman", 72)
font_small = pygame.font.SysFont("Arial", 36)

clock = pygame.time.Clock()


display_surface.fill((255, 255, 255))
display_surface.blit(image1, (0, 0))

text1 = font_big.render("Happy", True, (0, 0, 0))
text2 = font_big.render("Birthday", True, (0, 0, 0))

display_surface.blit(text1, (200, 180))
display_surface.blit(text2, (150, 260))

pygame.display.update()
pygame.time.delay(2000)


display_surface.fill((255, 255, 255))
display_surface.blit(image2, (0, 0))

text3 = font_small.render(
    "Hope you are having a great day",
    True,
    (0, 0, 0)
)

display_surface.blit(text3, (60, 250))

pygame.display.update()
pygame.time.delay(2000)



balloon_y = HEIGHT + 100

running_animation = True

while running_animation:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    
    display_surface.fill((135, 206, 235))  

    
    pygame.draw.ellipse(display_surface, (255, 0, 0),
                        (260, balloon_y, 80, 100))

  
    pygame.draw.line(display_surface, (0, 0, 0),
                     (300, balloon_y + 100),
                     (300, balloon_y + 170), 3)

   
    text_balloon = font_small.render(
        "Never give up and dream big!",
        True,
        (0, 0, 0)
    )

    display_surface.blit(text_balloon, (120, 80))

    pygame.display.update()


    balloon_y -= 3


    if balloon_y < -120:
        running_animation = False

    clock.tick(60)

display_surface.fill((255, 255, 255))
display_surface.blit(image3, (0, 0))

text4 = font_small.render(
    "Wish you a bright future ahead!",
    True,
    (0, 0, 0)
)

display_surface.blit(text4, (60, 250))

pygame.display.update()
pygame.time.delay(3000)

pygame.quit()