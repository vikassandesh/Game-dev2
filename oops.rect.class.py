import pygame 

screen = pygame.display.set_mode((600,600))

green = (0,255,0)
blue = (0,0,255)
red = (255,0,0)

black = (0,0,0)
white = (255,255,255)

screen.fill(white)

class rectangle():           #brackets are optional
    
    def __init__(self, color, dimensions):            #constructer is to initialize variables
        self.rect_surf = screen
        self.rect_color = color
        self.rect_size = dimensions
        
        
    def draw(self):
        self.Draw_Rect = pygame.draw.rect(self.rect_surf,
                                          self.rect_color,
                                          self.rect_size)
        
#create an object
green_rect = rectangle(green,(50,20,100,100)) #x,y,w,h

green_rect2 = rectangle(blue,(150,120,180,180))

green_rect3 = rectangle(red,(330,300,280,280))


         
            








running = True

while running:
    green_rect.draw()
    green_rect2.draw()
    green_rect3.draw()
    pygame.display.update()
    
    
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
    
    
    
    
    

