import json
import time
import pygame
import sys
from pathlib import Path


root_folder = Path(__file__).parents[1]
data_path = root_folder / "data/data_2000_2026.json"

with open(data_path, "r") as f:
    data = json.load(f)

# count the items in the dictionary
print("Records in the historical data: ", len(data))

# text speed based on length of records per hour
text_speed = 3600 / len(data)

pygame.init()
# define the RGB value
black = (255, 255, 255)
white = (0, 0, 0)
# assigning values to x and y variable
x = 480
y = 320

# define the font
font = pygame.font.SysFont("helvetica", 16, bold=True)

# creating window
resolution = pygame.display.get_desktop_sizes() 
print("SCREEN RESOLUTION: ", resolution[0])

flags = pygame.FULLSCREEN
gameWindow = pygame.display.set_mode(resolution[0], flags)
screen = pygame.display.get_surface()

# set middle of the screen axes
centerx=gameWindow.get_width()/2
centery=gameWindow.get_height()/2

# text's main loop
running=True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            running = False

    gameWindow.fill(black)

    # set header text
    text_header = font.render("PHOSPHATE ROCKET PRICE", 1, white, black)
    textpos = text_header.get_rect(centerx=centerx, centery=centery-50)
    gameWindow.blit(text_header, textpos)

    # set footer text with current constant value
    text_cur = font.render("CURRENT VALUE: 152.50 $/mt", 1, white, black)
    textpos = text_cur.get_rect(centerx=centerx, centery=centery+50)
    gameWindow.blit(text_cur, textpos)
    pygame.display.update()

    # set variable text sourced from data file (date and price)
    for key, value in data.items():
        text_var = font.render(f"{key}:  {value} $/mt", 1, white, black)
        # create the text's rectangle
        textpos = text_var.get_rect(centerx=centerx, centery=centery)
        gameWindow.blit(text_var, textpos)
        pygame.display.update()
        time.sleep(text_speed)
        screen.fill(black, (centerx-20, centery-20, 150, 50))

pygame.display.quit()
pygame.quit()
sys.exit()
