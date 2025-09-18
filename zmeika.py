import time
import random
import pygame
import pygame_menu
from pygame_menu import themes




pygame.init()
surface = pygame.display.set_mode((800, 450))


def set_difficulty(value, difficulty):
    print(value)
    print(difficulty)
    if value == (('Easy', 2), 1):
        speed = 15
    elif value == (('Hard', 1), 0):
        speed = 35
    else:
        speed = 25



def info():
    f = open("info for game.txt",'r')
    f.close()

def start_the_game():
    width, height = size = 800, 450
    clock = pygame.time.Clock()
    green = (0, 250, 154)
    white = (255, 255, 255)
    black = (0, 0, 0)
    spesialblacks = (255, 140, 0)
    spesial = (0, 128, 127)

    font_style = pygame.font.SysFont("d", 50)

    def score(score):
        pesial = (255,99,71)
        score_font = pygame.font.SysFont("comicsansms", 35)
        value = score_font.render("Your Score: " + str(score), True, pesial)
        screen.blit(value, [0, 0])

    def message(msg, color):
        mesg = font_style.render(msg, True, spesial)
        score(dlinna - 1)
        screen.blit(mesg, [150, 200])



    start = True

    p = 300
    p1 = 300
    xy = 0
    yy = 0

    game_close = False
    snake_List = []
    dlinna = 3

    pygame.mixer.music.load("sound_minecraft.mp3")
    pygame.mixer.music.play(-1, 30, 0)

    snb = 10
    foodx = round(random.randrange(0, width - snb) / 10.0) * 10.0
    foody = round(random.randrange(0, height - snb) / 10.0) * 10.0

    screen = pygame.display.set_mode(size)
    background_image = pygame.image.load('img.jpg')

    def snake(snb, snake_list):
        for x in snake_list:
            pygame.draw.rect(screen, green, [x[0], x[1], snb, snb])
    while start:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                start = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    xy = -snb
                    yy = 0
                elif event.key == pygame.K_RIGHT:
                    xy = snb
                    yy = 0
                elif event.key == pygame.K_UP:
                    xy = 0
                    yy = -snb
                elif event.key == pygame.K_DOWN:
                    xy = 0
                    yy = snb
            if p >= width or p < 0 or p1 >= height or p1 < 0:
                message("You Lose", spesial)
                pygame.display.update()
                time.sleep(3)
                start = False
            p += xy
            p1 += yy
            screen.blit(background_image, (0, 0))

            pygame.draw.rect(screen, spesialblacks, [foodx, foody, snb, snb])
            snake_Head = []

            snake_Head.append(p)

            snake_Head.append(p1)

            snake_List.append(snake_Head)

            if len(snake_List) > dlinna:
                del snake_List[0]
            for x in snake_List[:-1]:
                if x == snake_Head:
                    game_close = True

            snake(snb, snake_List)
            score(dlinna - 1)
            pygame.display.update()
            if p == foodx and p1 == foody:
                foodx = round(random.randrange(0, width - snb) / 10.0) * 10.0
                foody = round(random.randrange(0, height - snb) / 10.0) * 10.0
                dlinna += 1

            def set_difficulty(value, difficulty):
                if value == (('Easy', 2), 1) and difficulty == 2:
                    speed = 15000
                elif value == (('Hard', 1), 0) and difficulty == 1:
                    speed = 35000
                else:
                    speed = 25
                clock.tick(speed)

            pygame.display.update()

def level_menu():
    menu._open(level)


mytheme = themes.Theme(background_color=(0, 0, 0, 0), # transparent background
                title_background_color=(0, 128, 128),
                title_font_shadow=True,
                widget_padding=25,)


IMAGE_EXAMPLE_GRAY_LINES = pygame.image.load('img.jpg')
myimage = pygame_menu.baseimage.BaseImage(
    image_path='img.jpg',
    drawing_mode=pygame_menu.baseimage.IMAGE_MODE_REPEAT_XY,

)
mytheme.background_color = myimage

menu = pygame_menu.Menu(
    height=450,
    theme= mytheme,
    title='Zmeika 2.0',
    width=800
)



menu.add.text_input('Name: ', default='Cybepunker')
menu.add.button('Play', start_the_game)
menu.add.button('Levels', level_menu)
menu.add.button('Quit', pygame_menu.events.EXIT)
menu.add.button("Info", info)


level = pygame_menu.Menu('Select a Difficulty', 600, 400, theme=themes.THEME_DARK)
level.add.selector('Difficulty :', [('Hard', 1), ('Easy', 2)], onchange=set_difficulty)

loading = pygame_menu.Menu('Loading the Game...', 600, 400, theme=themes.THEME_DARK)
loading.add.progress_bar("Progress", progressbar_id="1", default=0, width=200, )

arrow = pygame_menu.widgets.LeftArrowSelection(arrow_size=(10, 15))

update_loading = pygame.USEREVENT + 0

while True:
    events = pygame.event.get()
    for event in events:
        if event.type == update_loading:
            progress = loading.get_widget("1")
            progress.set_value(progress.get_value() + 1)
            if progress.get_value() == 100:
                pygame.time.set_timer(update_loading, 0)
        if event.type == pygame.QUIT:
            exit()

    if menu.is_enabled():
        menu.update(events)
        menu.draw(surface)
        if (menu.get_current().get_selected_widget()):
            arrow.draw(surface, menu.get_current().get_selected_widget())

    pygame.display.update()


