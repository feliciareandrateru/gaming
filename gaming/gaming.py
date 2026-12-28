import pygame #menyiapkan modul pygame
from pygame.locals import * #menyiapkan modul pygame.locals
from sys import exit #menyiapkan modul exit
from images import * #menyiapkan modul images

WIDTH, HEIGHT = 1440, 800
padding = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT)) #set ukuran window
pygame.init() #always need to initialize pygame 
#gaming/images/park.jpeg
window = pygame.display.set_mode((WIDTH, HEIGHT))#measuring window size 
pygame.display.set_caption("game in dreamcore") #set caption for the window
clock = pygame.time.Clock() #perform bikin stabil
font = pygame.font.Font(None, 30)  # Set the font and size for the text

def load_fullscreen(path):
    img = pygame.image.load(path).convert()
    img_ratio = img.get_width() / img.get_height()
    screen_ratio = WIDTH / HEIGHT
    if img_ratio > screen_ratio:
        new_width = WIDTH
        new_height = int(WIDTH / img_ratio)
    else:
        new_height = HEIGHT
        new_width = int(HEIGHT * img_ratio)
    img = pygame.transform.scale(img, (new_width, new_height))
    x = (WIDTH - new_width) // 2
    y = (HEIGHT - new_height) // 2
    return img.subsurface((x, y, WIDTH, HEIGHT))

#background_image = pygame.transform.scale(pygame.image.load("gaming/images/park.jpeg"), (WIDTH, HEIGHT))  # Load the background image   
background = load_fullscreen("gaming/images/park.jpeg")  # Load the background image
#forest_animal = load_fullscreen("gaming/images/forest.gif")  # Load the forest background
#street_afternoon = load_fullscreen("gaming/images/afternoon_street.png.jpeg")  # Load the street afternoon background
#girl = load_fullscreen("gaming/images/girl.png")  # Load the girl image
#afternoon_street = load_fullscreen("gaming/images/afternoonstreet.png.jpeg")  # Load the afternoon street background
#street = load_fullscreen("gaming/images/street.png.jpeg")  # Load the street background
#final_background = load_fullscreen("gaming/images/final_background.png")  # Load the final background


window.blit(background, (0,0))  # Display the background image

def load_character(path):
    img = pygame.image.load(path).convert_alpha()
    width = round(img.get_width() * img.get_height())
    height = round(img.get_height() * img.get_width())
    return pygame.transform.scale(img, (width, height))

fairy = load_character("gaming/images/fairy_Godmother.png", 300)  # Load the fairy character image

def draw_text_box(text):

    box_width = WIDTH - 70
    box_height = 120

    box_rect = pygame.Rect(
        40,
        HEIGHT - box_height - 40,
        box_width,
        box_height
    )

    # Draw dialogue box
    pygame.draw.rect(
        window,
        (0, 0, 0),
        box_rect,
        border_radius=20
    )

    # Wrap text into multiple lines
    words = text.split()
    lines = []
    current_line = ""

    max_width = box_width - padding * 2

    for word in words:
        test_line = current_line + word + " "

        if font.size(test_line)[0] <= max_width:
            current_line = test_line
        else:
            if current_line:
                lines.append(current_line.strip())
            current_line = word + " "

    if current_line:
        lines.append(current_line.strip())

    # Display text
    y = box_rect.y + padding

    for line in lines:
        text_surface = font.render(
            line, True, (255, 255, 255)
        )

        window.blit(
            text_surface,
            (box_rect.x + padding, y)
        )

        y += font.get_height() + 5


def fade_to(scene):
    fade_surface = pygame.Surface((WIDTH, HEIGHT))
    fade.fill((255, 255, 255))

    for a in range(0, 255, 5):
        fade_surface.set_alpha(a)
        window.blit(scene, (0, 0))
        window.blit(fade_surface, (0, 0))
        pygame.display.update()
        pygame.time.delay(10)

    screen.blit(scene, (0, 0))

    for a in range(255, 0, -5):
        fade_surface.set_alpha(a)
        window.blit(scene, (0, 0))
        window.blit(fade_surface, (0, 0))
        pygame.display.update()
        pygame.time.delay(10)


def draw():
    window.blit(background, (0, 0))  # Display the background image
    #window.blit(forest_animal, (0, 0))  # Display the forest background
    #window.blit(street, (0, 0))  # Display the street background
    #window.blit(street_afternoon, (0, 0))  # Display the street afternoon background
    #window.blit(afternoon_street, (0, 0))  # Display the afternoon street background
    #window.blit(girl, (0, 0))  # Display the girl image
    #window.blit(final_background, (0, 0))  # Display the final background
    window.blit(fairy, (100, 100))  # Display the fairy character image

while True:
    for event in pygame.event.get(): #processing event
        if event.type == pygame.QUIT: #player press x in window or device close the window
            pygame.quit()
            exit()

    draw_text_box("knock knock!") #draw text on the window
    pygame.display.update() #update the display
    clock.tick(60)  # Limit the frame rate to 60 FPS
