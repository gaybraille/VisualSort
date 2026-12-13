import pygame
from random import randint

# pygame setup
pygame.init()
screen = pygame.display.set_mode((800, 600))
# app_title = pygame.font.Font("assets/fonts/yoster.ttf", 45)
label = pygame.font.Font("assets/fonts/Pixelbasel.ttf", 36)
clock = pygame.time.Clock()
running = True
dt = 0

# changes which sorting algorithm is selected
def switch_sort(dir, num_sorts):
    global current_sort
    # if left arrow clicked
    if dir == 0:
        if (current_sort - 1) >= 0:
            current_sort -= 1
        else:
            # wraps list to end
            current_sort = num_sorts - 1
    #if right arrow clicked
    if dir == 1:
        if (current_sort + 1) <= 1:
            current_sort += 1
        else:
            # wraps list to start
            current_sort = 0

# changes with which speed the list will get sorted
def switch_wait_time(dir):
    global wait_time
    # if left arrow clicked
    if dir == 0:
        if (wait_time - 2) >= 0:
            wait_time -= 2
    #if right arrow clicked
    if dir == 1:
        if (wait_time + 2) <= 120:
            wait_time += 2

# checks which algorithm is active, and sorts the list accordingly
def start_sorting():
    if current_sort == 0:
        bubble_sort(li)
    elif current_sort == 1:
        insertion_sort(li)

# refreshes all text/button UI
def show_gui():
    # visual_sort = app_title.render("Visual Sort", True, "white")
    # screen.blit(visual_sort, (screen.get_width() // 2 - (12 * 11), screen.get_height() // 10))

    screen.blit(asc_button, asc_rect)
    screen.blit(play_button, play_rect)
    screen.blit(rand_button, rand_rect)

    sort_text = ""
    if current_sort == 0:
        sort_text = "Bubble Sort"
    elif current_sort == 1:
        sort_text = "Insertion Sort"

    sort_label = label.render(sort_text, True, "white")
    sort_rect = sort_label.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2 + 120))
    screen.blit(sort_label, sort_rect)

    speed_label = label.render(f"{wait_time}", True, "white")
    speed_rect = speed_label.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2 + 180))
    screen.blit(speed_label, speed_rect)

    screen.blit(sort_button_l, sort_rect_l)
    screen.blit(sort_button_r, sort_rect_r)
    screen.blit(wait_button_l, wait_rect_l)
    screen.blit(wait_button_r, wait_rect_r)

def refresh_screen(duration=0):
    screen.fill("black")
    draw_bars(li)
    show_gui()
    pygame.display.flip()
    pygame.time.wait(duration)

def change_colour(status, arr, *positions):
    for pos in positions:
        # changes status value to parameter colour
        arr[pos][1] = status

# performs post-sort visual (for fun)
def check_sort(arr):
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
                         rect=((screen.get_width() // 2) + ((10 * pos) + pos),
                                                              # places all bars on the horizon
                                                              screen.get_height() // 2 - values_list[i][0],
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
                refresh_screen(wait_time) # display changes
                change_colour(0, arr, i - 1, i) # colour them back to default
                i += 1
            else:
                if arr[i - 1] < arr[i]:
                    arr[i - 1], arr[i] = arr[i], arr[i - 1]  # Swap
                    swapped = True
                change_colour(1, arr, i - 1, i) # colour current bars to red
                refresh_screen(wait_time) # display changes
                change_colour(0, arr, i - 1, i) # colour them back to default
                i += 1
        if n < len(arr):
            change_colour(0, arr, n)
        n -= 1  # unsorted list has one less element
        change_colour(2, arr, n)
    check_sort(arr)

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
                refresh_screen(wait_time // 2) # display changes
                change_colour(0, arr, j, j + 1) # colour current bars to red
                j -= 1
                change_colour(2, arr, i) # make sure sorted bar is green
        else:
            while j >= 0 and x > arr[j][0]:
                arr[j + 1][0] = arr[j][0] # swap values
                change_colour(1, arr, j, j + 1) # colour current bars to red
                refresh_screen(wait_time // 2) # display changes
                change_colour(0, arr, j, j + 1) # colour current bars to red
                j -= 1
                change_colour(2, arr, i) # make sure sorted bar is green
        change_colour(0, arr, i)
        refresh_screen(wait_time // 2)
        arr[j + 1][0] = x  # do the insertion
        i += 1
    check_sort(arr)

# generate initial list
li = generate_values(50, 1, 200)
ascending = True # ascending by default
current_sort = 0 # bubble sort selected by default
wait_time = 2 # lowest wait time by default

# ascending/descending sort button
asc_button = pygame.image.load("assets/sprites/ascending.png").convert_alpha()
asc_button = pygame.transform.scale(asc_button, (27, 27))
asc_rect = asc_button.get_rect(center=(screen.get_width() // 2 - 54, screen.get_height() // 2 + 30))
screen.blit(asc_button, asc_rect)

#play button
play_button = pygame.image.load("assets/sprites/play_button.png").convert_alpha()
play_button = pygame.transform.scale(play_button, (27, 27))
play_rect = play_button.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2 + 30))
screen.blit(play_button, play_rect)

#randomize list button
rand_button = pygame.image.load("assets/sprites/rand_button.png").convert_alpha()
rand_button = pygame.transform.scale(rand_button, (27, 27))
rand_rect = rand_button.get_rect(center=(screen.get_width() // 2 + 54, screen.get_height() // 2 + 30))
screen.blit(rand_button, rand_rect)

# move sorting list left button (current_sort - 1)
sort_button_l = pygame.image.load("assets/sprites/dir_button.png").convert_alpha()
sort_button_l = pygame.transform.scale(sort_button_l, (21, 21))
sort_button_l = pygame.transform.flip(sort_button_l, True, False)
sort_rect_l = sort_button_l.get_rect(center=(screen.get_width() // 2 - 120, screen.get_height() // 2 + 120))
screen.blit(sort_button_l, sort_rect_l)

# move sorting list right button (current_sort + 1)
sort_button_r = pygame.image.load("assets/sprites/dir_button.png").convert_alpha()
sort_button_r = pygame.transform.scale(sort_button_r, (21, 21))
sort_rect_r = sort_button_r.get_rect(center=(screen.get_width() // 2 + 120, screen.get_height() // 2 + 120))
screen.blit(sort_button_r, sort_rect_r)

# decrease wait time button
wait_button_l = pygame.image.load("assets/sprites/dir_button.png").convert_alpha()
wait_button_l = pygame.transform.scale(wait_button_l, (21, 21))
wait_button_l = pygame.transform.flip(wait_button_l, True, False)
wait_rect_l = wait_button_l.get_rect(center=(screen.get_width() // 2 - 60, screen.get_height() // 2 + 180))
screen.blit(wait_button_l, wait_rect_l)

# increase wait time button
wait_button_r = pygame.image.load("assets/sprites/dir_button.png").convert_alpha()
wait_button_r = pygame.transform.scale(wait_button_r, (21, 21))
wait_rect_r = wait_button_r.get_rect(center=(screen.get_width() // 2 + 60, screen.get_height() // 2 + 180))
screen.blit(wait_button_r, wait_rect_r)


while running:
    for event in pygame.event.get():
        # checks if exit button on app window is clicked
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            # quit app
            if event.key == pygame.K_ESCAPE:
                running = False
            # toggle ascending/descending
            elif event.key == pygame.K_z:
                if ascending:
                    ascending = False
                else:
                    ascending = True
                #changes the button visuals
                asc_button = pygame.transform.flip(asc_button, True, False)
            # start sorting
            elif event.key == pygame.K_x or event.key == pygame.K_SPACE:
                start_sorting()
            # randomize values
            elif event.key == pygame.K_c or event.key == pygame.K_TAB:
                li = generate_values(50, 1, 200)
            # move sorting list left
            elif event.key == pygame.K_a:
                switch_sort(0, 2)
            # move sorting list right
            elif event.key == pygame.K_d:
                switch_sort(1, 2)
            # decrease wait time
            elif event.key == pygame.K_LEFT:
                switch_wait_time(0)
            # increase wait time
            elif event.key == pygame.K_RIGHT:
                switch_wait_time(1)
        if event.type == pygame.MOUSEBUTTONDOWN:
            # toggle ascending/descending
            if asc_rect.collidepoint(event.pos):
                if ascending:
                    ascending = False
                else:
                    ascending = True
                # changes the button visuals
                asc_button = pygame.transform.flip(asc_button, True, False)
            # start sorting
            elif play_rect.collidepoint(event.pos):
                start_sorting()
            # randomize values
            elif rand_rect.collidepoint(event.pos):
                li = generate_values(50, 1, 200)
            # move sorting list left
            elif sort_rect_l.collidepoint(event.pos):
                switch_sort(0, 2)
            # move sorting list right
            elif sort_rect_r.collidepoint(event.pos):
                switch_sort(1, 2)
            # decrease wait time
            elif wait_rect_l.collidepoint(event.pos):
                switch_wait_time(0)
            # increase wait time
            elif wait_rect_r.collidepoint(event.pos):
                switch_wait_time(1)

    refresh_screen()

    # limits framerate to 60 fps
    dt = clock.tick(60) / 1000

pygame.quit()