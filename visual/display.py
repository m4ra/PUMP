import time
import pygame

data = {
        "2024/01": 150, 
        "2024/02": 90, 
        "2024/03": 88,
        "2024/04": 44,
        "2024/05": 111
        }
pygame.init()
# define the RGB value
white = (255, 255, 255)
black = (0, 0, 0)
red = (0, 255, 0)
# assigning values to x and y variable
x = 480
y = 320

# define the font
font = pygame.font.SysFont("grandola", 16)

# creating window
resolution = pygame.display.get_desktop_sizes() 
print(resolution)

flags = pygame.FULLSCREEN

gameWindow = pygame.display.set_mode(resolution[0], flags)
#animation speed
screen = pygame.display.get_surface()
centerx=gameWindow.get_width()/2
centery=gameWindow.get_height()/2

# game's main loop
running = True
while running:
    gameWindow.fill(black)
    text = font.render("PHOSPHATE", 1, (255, 255, 255), black)
    textpos = text.get_rect(centerx=centerx, centery=centery-50)
    gameWindow.blit(text, textpos)

    text_cur = font.render("CURRENT VALUE: 152.50 $/mt", 1, (255, 255, 255), black)
    textpos = text_cur.get_rect(centerx=centerx, centery=centery+50)
    gameWindow.blit(text_cur, textpos)
    pygame.display.update()

    for key, value in data.items():
        text = font.render(f"{key}:  {value} $/mt", 1, (255, 255, 255), black)
        # create the text's rectangle
        textpos = text.get_rect(centerx=centerx, centery=centery)
        gameWindow.blit(text, textpos)
        pygame.display.update()
        time.sleep(2)
        screen.fill(black, (centerx-20, centery-20, 150, 50))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
pygame.quit()
