import json
import time
import pygame
import struct
import sys
from pathlib import Path
from pymodbus.client import ModbusSerialClient


root_folder = Path(__file__).parents[1]
data_path = root_folder / "data/data_2000_2026.json"

with open(data_path, "r") as f:
    data = json.load(f)

# count the items in the dictionary
print("Records in the historical data: ", len(data))

# text speed based on length of records per hour
text_speed = int(3600 / len(data))

pygame.init()
# define the RGB value
black = (255, 255, 255)
white = (0, 0, 0)
# assigning values to x and y variable
x = 480
y = 320

# define the font
font = pygame.font.SysFont("helvetica", 22, bold=True)

# creating window
resolution = pygame.display.get_desktop_sizes() 
print("SCREEN RESOLUTION: ", resolution[0])

flags = pygame.FULLSCREEN
gameWindow = pygame.display.set_mode(resolution[0], flags)
screen = pygame.display.get_surface()

# set middle of the screen axes
centerx=gameWindow.get_width()/2
centery=gameWindow.get_height()/2
 
# set up serial modbus connex

client = ModbusSerialClient(
    port="/dev/ttyACM0",
    baudrate=9600,
    parity="N",
    stopbits=1,
    bytesize=8,
    timeout=1
)

client.connect()
print("Is pi connected to the pump?")
if client.connected:
    print("Yes")
else: print("No")

# pump device id can be set manually on the physical pump's rs485 interface control
device_id = 1

# change pump's speed
def pump_speed(speed):
    raw = struct.pack('>f', speed)              # big-endian float
    reg1, reg2 = struct.unpack('>HH', raw)      # two 16-bit registers
    client.write_register(0x3001, reg1, device_id=device_id)

# start the pump
def pump_state(state):
    client.write_coil(0x1001, state, device_id=device_id)

def handle_events():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                return False
        if event.type == pygame.MOUSEBUTTONDOWN:
            return False
    return True

# main loop
running=True
while running:
    running = handle_events()
    if not running:
        break

    gameWindow.fill(black)

    # set header text
    text_header = font.render("PHOSPHATE ROCK PRICE", 1, white, black)
    textpos = text_header.get_rect(centerx=centerx, centery=centery-80)
    gameWindow.blit(text_header, textpos)

    # set footer text with current constant value
    text_cur = font.render("CURRENT VALUE: 152.50 $/mt", 1, white, black)
    textpos = text_cur.get_rect(centerx=centerx, centery=centery+80)
    gameWindow.blit(text_cur, textpos)
    pygame.display.update()

    # set variable text sourced from data file (date and price)
    for key, value in data.items():
        running = handle_events()
        if not running:
            break
        # change the pump speed if phosphate price is higher than 300
        if float(value) >= 240.0:
            print(f"{key} SPIKE")
            if client.connected:
                pump_speed(100.0)
            text_var = font.render(f"{key}:  {value} $/mt SPIKE", 1, white, black)
        else:
            if client.connected:
                pump_speed(60.0)
            text_var = font.render(f"{key}:  {value} $/mt", 1, white, black)
        # create the text's rectangle
        textpos = text_var.get_rect(centerx=centerx, centery=centery)
        gameWindow.blit(text_var, textpos)
        pygame.display.update()
        pygame.time.wait(text_speed)
#        time.sleep(text_speed)
        screen.fill(black, (centerx-200, centery-20, 400, 50))

if client.connected:
    client.close()
    print("Disconnected")

pygame.display.quit()
pygame.quit()
sys.exit()
