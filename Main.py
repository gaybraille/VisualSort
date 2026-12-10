# Example file showing a circle moving on screen
import pygame
from random import randint

# pygame setup
pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
running = True
dt = 0

ascending = True
li = []

def refresh_screen(wait_time=0):
    screen.fill("black")
    draw_bars(li)
    pygame.display.flip()
    pygame.time.delay(wait_time)

def change_colour(status, arr, *positions):
    for pos in positions:
        # changes status value to parameter colour
        arr[pos][1] = status

# performs post-sort visual (for fun)
def check_sort(arr, wait_time):
    i = 0
    # colours current bar green
    while i < len(arr):
        arr[i][1] = 2
        refresh_screen(wait_time)
        i += 1

    i = 0
    # colours every bar back to default
    while i < len(arr):
        arr[i][1] = 0
        i += 1
    refresh_screen()


#generates the random height values for the list
def generate_values(num_values, min_value, max_value):
    values_list = []
    i = 0
    while i < num_values:
        # adds a random height value to the list
        values_list.append([randint(min_value, max_value), 0])
        i += 1
    return values_list

def draw_bars(values_list):
    i = 0
    pos = -(len(values_list) // 2)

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
                         rect=((screen.get_width() / 2) + ((10 * pos) + (pos)),
                                                              # places all bars on the horizon
                                                              screen.get_height() / 2 - values_list[i][0],
                                                              10,
                                                               # changes the height to the list value
                                                              values_list[i][0]))
        i += 1
        pos += 1

def bubble_sort(arr):
    n = len(arr)
    swapped = True
    while swapped:
        swapped = False
        i = 1
        while i < n:
            if ascending:
                if arr[i - 1] > arr[i]:
                    arr[i - 1], arr[i] = arr[i], arr[i - 1]  # swap values
                    swapped = True
                change_colour(1, arr, i - 1, i) # colour current bars to red
                refresh_screen(2) # display changes
                change_colour(0, arr, i - 1, i) # colour them back to default
                i += 1
            else:
                if arr[i - 1] < arr[i]:
                    arr[i - 1], arr[i] = arr[i], arr[i - 1]  # Swap
                    swapped = True
                change_colour(1, arr, i - 1, i) # colour current bars to red
                refresh_screen(2) # display changes
                change_colour(0, arr, i - 1, i) # colour them back to default
                i += 1
        if n < len(arr):
            change_colour(0, arr, n)
        n -= 1  # unsorted list has one less element
        change_colour(2, arr, n)
    check_sort(arr, 2)

def insertion_sort(arr):
    i = 1
    while i < len(arr):
        x = arr[i][0]  # x is the value to insert
        change_colour(2, arr, i)
        j = i - 1
        if ascending:
            while j >= 0 and x < arr[j][0]:
                arr[j + 1][0] = arr[j][0] # swap values
                change_colour(1, arr, j, j + 1) # colour current bars to red
                refresh_screen(2) # display changes
                change_colour(0, arr, j, j + 1) # colour current bars to red
                j -= 1
                change_colour(2, arr, i) # make sure sorted bar is green
        else:
            while j >= 0 and x > arr[j][0]:
                arr[j + 1][0] = arr[j][0] # swap values
                change_colour(1, arr, j, j + 1) # colour current bars to red
                refresh_screen(2) # display changes
                change_colour(0, arr, j, j + 1) # colour current bars to red
                j -= 1
                change_colour(2, arr, i) # make sure sorted bar is green
        change_colour(0, arr, i)
        refresh_screen(2)
        arr[j + 1][0] = x  # do the insertion
        i += 1
    check_sort(arr, 2)

while running:
    # checks if X button is clicked
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_TAB]:  # if Tab key pressed
        # assigns the general list variable random values
        li = generate_values(50, 1, 200)
    # if A key pressed, toggle ascending/descending
    elif keys[pygame.K_a]: # if A key pressed
        if ascending:
            ascending = False
            print("Descending")
        else:
            ascending = True
            print("Ascending")
    elif keys[pygame.K_1]: # if 1 key pressed
        print("Bubble sort")
        bubble_sort(li)
    elif keys[pygame.K_2]: # if 2 key pressed
        print("Insertion sort")
        insertion_sort(li)

    refresh_screen()

    # limits framerate to 60 fps
    dt = clock.tick(60) / 1000

pygame.quit()