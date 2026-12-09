# Example file showing a circle moving on screen
import pygame
from random import randint

# pygame setup
pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
running = True
dt = 0

li = []

#generates the random height values for the list
def generate_values(num_values, min_value, max_value):
    values_list = []
    i = 0
    while i < num_values:
        # adds a random height value to the list
        values_list.append((randint(min_value, max_value), 0))
        i += 1
    return values_list

def draw_bars(values_list):
    i = 0

    pos = -len(values_list) // 2

    while i < len(values_list):
        # default colour
        if values_list[i][1] == 0:
            col = "white"
        # when in process of being sorted
        elif values_list[i][1] == 1:
            col = "red"
        # most recently sorted
        else:
            col = "green"

        pygame.draw.rect(surface=screen,
                         color=col,
                         rect=((screen.get_width() / 2) - ((10 * pos) + (pos * 3)),
                                                              # places all bars on the horizon
                                                              screen.get_height() / 2 - values_list[i][0],
                                                              10,
                                                              # changes the height to the list value
                                                              values_list[i][0]))
        i += 1
        pos += 1

while running:
    # checks if X button is clicked
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # refreshes game window
    screen.fill("black")

    keys = pygame.key.get_pressed()
    if keys[pygame.K_TAB]:  # if Tab key pressed
        # assigns the general list variable random values
        li = generate_values(50, 1, 200)

    # draws bars with given value data
    draw_bars(li)

    # displays info
    pygame.display.flip()

    # limits framerate to 60 fps
    dt = clock.tick(60) / 1000

pygame.quit()