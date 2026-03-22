#snakegameproject
import pygame
import sys
import random


class Snake:
    def __init__(self):
        if body: # if there's a segment, add one just before it
            self.i = body[-1].i - 1
        else:
            self.i = len(history) - 2 # if there isn't a segment, however, add a new one just before the head
        self.x, self.y = history[self.i][0], history[self.i][1] # take the coordinates from the history of the head
        self.render = pygame.image.load('eating_apple_thingy/thingybody.png') # load a ssegment
        screen.blit(self.render, (self.x, self.y)) # and render it on the screen
        grid[self.x//50][self.y//50] = "b" # sign it's area on the grid as a part of the body
        body.append(self) # add it to the body for updating later
    
    def upt(self):
        self.x, self.y = history[self.i][0], history[self.i][1] # update x and y and render the segment
        screen.blit(self.render, (self.x, self.y))
        self.i += 1

pygame.init() # start pygame

clock = pygame.time.Clock() # for the fps
tickRate = 1 # the fps, to change the the fps mid-game

width, height = 650, 500 # of the screen varible (display)
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Eating Apples Thingy") # caption

grid = [[0 for _ in range(height//50)] for _ in range(width//50)] # make a grid

head = pygame.image.load('eating_apple_thingy/thingyhead.png') # the head of the player image
bodytexture = pygame.image.load('eating_apple_thingy/thingybody.png') # the body of the player image
losingScreen = pygame.image.load('eating_apple_thingy/youlostscreen.png') # the screen that appears when one loses, aka when you bite your self or hit the wall
winningScreen = pygame.image.load('eating_apple_thingy/winningscreen.png') # the screen that appears when one wins, you can adjust the winning condition on line :149


apple = pygame.image.load('eating_apple_thingy/apple.png') # the apple texture
apple_XandY = [None, None] # the apple, later on, coordinates on the grid



headX, headY = 300, 250 # head coordinates
screen.blit(head, (headX, headY))
body = [] # body segments container for updating them
history = [] # the coordiantes of the head so the body segmenats can render there

direction = "r" # current moving direction

Xdirdis = {"l":-1, "r":1, "u":0, "d":0}
Ydirdis = {"l":0, "r":0, "u":-1, "d":1}

playing = False # for moving the player smoothly
lost = False # it's confusing but this is for losing and that's for starting playing when pressing a key
won = False

score = 0 # score
font = pygame.font.SysFont(None, 36)


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit() # quitting the game

        elif event.type == pygame.KEYDOWN and not lost: # changing direction of player
            key = event.key
            if key == pygame.K_DOWN and direction != "u":
                if direction == "l":
                    head = pygame.transform.rotate(head, 90) # rotation handling
                elif direction == "r":
                    head = pygame.transform.rotate(head, -90)
                direction = "d"

            elif key == pygame.K_UP and direction != "d":
                if direction == "l":
                    head = pygame.transform.rotate(head, -90)
                elif direction == "r":
                    head = pygame.transform.rotate(head, 90)
                direction = "u"

            elif key == pygame.K_LEFT and direction != "r":
                if direction == "u":
                    head = pygame.transform.rotate(head, 90)
                elif direction == "d":
                    head = pygame.transform.rotate(head, -90)
                direction = "l"

            elif key == pygame.K_RIGHT and direction != "l":
                if direction == "u":
                    head = pygame.transform.rotate(head, -90)
                elif direction == "d":
                    head = pygame.transform.rotate(head, 90)
                direction = "r"

            playing = True # starting to move
            break
    
    if playing and not lost and not won:

        screen.fill((0,0,0)) # remove the remnants
        if body:
            grid[body[-1].x//50][body[-1].y//50] = None # remove the trace, so apples can spawn
        else:
            grid[headX//50][headY//50] = None

        headX += (50*Xdirdis[direction])
        headY += (50*Ydirdis[direction]) # update x or y using the dict
        history.append([headX, headY]) # add to history for segmets


        if not (0 <= headX < width) or not (0 <= headY < height): # if the head exceeded the screen, print lost
            headX -= (50*Xdirdis[direction])
            headY -= (50*Ydirdis[direction]) # take off the 50 so the head stays in the screen

            playing = False # stop updating things
            lost = True 


        if grid[headX//50][headY//50] == "a": # if there's an apple, eat it and increment the score
            apple_XandY[0], apple_XandY[1] = None, None # so the if statement bellow can be triggered
            score += 1
            Snake() # add a body segment
        elif grid[headX//50][headY//50] == "b": # if user bites themself, they lose
            playing = False
            lost = True
        grid[headX//50][headY//50] = "b" # sign the head area as occupied

        for seg in body:
            seg.upt() # render and update body segments

        if apple_XandY[0] != None and grid[apple_XandY[0]][apple_XandY[1]] == "a": # if there's an apple there, print it
            screen.blit(apple, (apple_XandY[0]*50 + 12, apple_XandY[1]*50 + 12))
        else: # if there isn't an apple, generate one and print it
            Xrand, Yrand = random.randint(0, width//50 - 1), random.randint(0, height//50 - 1)
            if not grid[Xrand][Yrand]: # if the random place generated is occupied, skip the generating
                grid[Xrand][Yrand] = "a"
                apple_XandY[0], apple_XandY[1] = Xrand, Yrand
                screen.blit(apple, (Xrand*50 + 12, Yrand*50 + 12))

    screen.blit(head, (headX, headY)) # print the head

    scoreOnScreenText = font.render(f"Score: {score}", True, (255,255,255))
    screen.blit(scoreOnScreenText, (10, 10)) # print score

    if tickRate < 15: tickRate = score//2 + 1 # speeding up the game and the winning condition
    else: 
        screen.blit(winningScreen, (50, 100)) # when user exceeds the max tickRate, they win
        won = True # so everything stops
    
    if lost: 
        screen.blit(losingScreen, (width//2 - losingScreen.get_width()//2 ,height//2 - losingScreen.get_height()//2)) # print the losing screen
            

    pygame.display.update()

    clock.tick(tickRate)


