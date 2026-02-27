import pygame 

pygame.init()
white= (0,0,100)
clock= pygame.time.Clock()

screen= pygame.display.set_mode((400,500))
pygame.display.set_caption("image")
image= pygame.image.load("pacman.png")
size= (50,50)
image= pygame.transform.scale(image,size)
position= (0,0)

while True:
    screen.fill(white)
    screen.blit(image,position)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()

    pygame.display.flip()