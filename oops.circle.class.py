import pygame

pygame.init()

screen = pygame.display.set_mode((600, 600))

green = (0, 255, 0)
blue = (0, 0, 255)
red = (255, 0, 0)

black = (0, 0, 0)
white = (255, 255, 255)

screen.fill(white)

class circle():

    # Constructor to initialize variables
    def __init__(self, color, position, radius):
        self.circle_surf = screen
        self.circle_color = color
        self.circle_position = position
        self.circle_radius = radius

    def draw(self):
        self.Draw_Circle = pygame.draw.circle(
            self.circle_surf,
            self.circle_color,
            self.circle_position,
            self.circle_radius
        )


# Create objects
green_circle = circle(green, (100, 100), 50)
blue_circle = circle(blue, (250, 250), 90)
red_circle = circle(red, (450, 450), 130)


running = True

while running:
    green_circle.draw()
    blue_circle.draw()
    red_circle.draw()

    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()
 
        