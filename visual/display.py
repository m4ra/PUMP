import json
import time
import pygame
from pathlib import Path


root_folder = Path(__file__).parents[1]
data_path = root_folder / "data/data.json"

with open(data_path, "r") as f:
    data = json.load(f)

# count the items in the dictionary
print("Records in the historical data: ", len(data))

# animation speed
speed = 3600 / len(data)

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
        time.sleep(speed)
        screen.fill(black, (centerx-20, centery-20, 150, 50))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
pygame.quit()
