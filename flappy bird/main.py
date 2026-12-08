import pygame

pygame.init()

#setting constants
WIDTH = 860
HEIGHT = 830

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird Game")

#loading the images
background = pygame.image.load("images/bg.png")
ground = pygame.image.load('images/ground.png')

#game variables
ground_x = 0
scroll_speed = 4

class Bird(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        image1 = pygame.image.load("images/bird1.png")
        image2 = pygame.image.load("images/bird2.png")
        image3 = pygame.image.load("images/bird3.png")
        self.images = [image1, image2, image3]
        self.index = 0
        self.counter = 0
        self.image = self.images[self.index]


def draw():
    screen.fill('white')
    screen.blit(background, (0,0))
    screen.blit(ground, (ground_x, 665))
    pygame.display.update()


def main():
    global ground_x
    while True:
        draw()

        ground_x -= scroll_speed
        if  ground_x < -35:
            ground_x = 0

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                exit()


main()

