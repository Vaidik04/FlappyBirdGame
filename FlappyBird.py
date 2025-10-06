import random
import sys
import pygame
from pygame.locals import *


FPS = 32
SCREENWIDTH = 300
SCREENHEIGHT = 500
SCREEN = pygame.display.set_mode((SCREENWIDTH, SCREENHEIGHT))
GROUNDY = SCREENHEIGHT * 0.8
GAME_SPRITES = {}
GAME_SOUNDS = {}
PLAYER = 'Flappy Bird/Gallery/Flappy Bird.png'
BACKGROUND = 'Flappy Bird/Gallery/Flappy Bird Background.png'
PIPE = 'Flappy Bird/Gallery/Flappy Bird Pipe.png'

def welcomeScreen():

    playerx = int(SCREENWIDTH/5)
    playery = int((SCREENHEIGHT - GAME_SPRITES['player'].get_height())/2)
    messagex = int((SCREENWIDTH - GAME_SPRITES['message'].get_width())/2)
    messagey = int((SCREENHEIGHT*0.13))
    basex = 0
    while True:
        for event in pygame.event.get():
            if event.type == QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE):
                pygame.quit()
                sys.exit()


            elif event.type==KEYDOWN and (event.key==K_SPACE or event.key == K_UP):
                return
            else:
                SCREEN.blit(GAME_SPRITES['background'], (0, 0))
                SCREEN.blit(GAME_SPRITES['player'], (playerx, playery))
                SCREEN.blit(GAME_SPRITES['message'], (messagex, messagey))
                SCREEN.blit(GAME_SPRITES['base'], (basex, GROUNDY))
                pygame.display.update()
                FPSCLOCK.tick(FPS)


def mainGame():
    score = 0
    playerx = int(SCREENWIDTH/5)
    playery = int(SCREENWIDTH/2)
    basex = 0


    newPipe1 = getRandomPipe()
    newPipe2 = getRandomPipe()


    upperPipes = [
        {'x': SCREENWIDTH + 200, 'y': newPipe1[0]['y']},
        {'x': SCREENWIDTH + 200 + (SCREENWIDTH/2), 'y': newPipe1[1]['y']}
    ]

    lowerPipes = [
        {'x': SCREENWIDTH + 200, 'y': newPipe1[0]['y']},
        {'x': SCREENWIDTH + 200 + (SCREENWIDTH / 2), 'y': newPipe2[1]['y']}
    ]

    pipeVelX = -4

    playerVelY = -9
    playerMaxVelY = 10
    playerMinVelY = -8
    playerAccY = 1

    plalyerFlapAccv = -8
    playerFlapped = False


    while True:
        for event in pygame.event.get():
            if event.type == QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE):
                pygame.quit()
                sys.exit()
            if event.type == KEYDOWN and (event.key == K_SPACE or event.key == K_UP):
                if playery > 0:
                    playerVelY = plalyerFlapAccv
                    playerFlapped = True
                    GAME_SOUNDS['wing'].play()


        crashTest = isCollide(playerx,playery,upperPipes,lowerPipes)

        if crashTest:
            return


        playerMidPos = playerx + GAME_SPRITES['player'].get_width()/2
        for pipe in upperPipes:
            pipeMidPos = pipe['x'] = GAME_SPRITES['pipe'][0].get_width()/2
            if pipeMidPos <= playerMidPos < pipeMidPos + 4:
                score += 1
                print(f"Your score is {score}")
                GAME_SOUNDS['point'].play()


        if playerVelY < playerMaxVelY and not playerFlapped:
            playerVelY += playerAccY

        if playerFlapped:
            playerFlapped = False
        playerheight = GAME_SPRITES['player'].get_height()
        playery = playery + min(playerVelY,GROUNDY - playery - playerheight)


        for upperPipes, lowerPipes in zip(upperPipes, lowerPipes):
            upperPipes['x'] += pipeVelX
            lowerPipes['x'] += pipeVelX


        if 0 < upperPipes[0]['x'] < 5:
            newpipe = getRandomPipe()
            upperPipes.append(newpipe[0])
            lowerPipes.append(newpipe[1])


        if upperPipes[0]['x'] <- GAME_SPRITES['pipe'][0].get_width():
            upperPipes.pop(0)
            lowerPipes.pop(0)

        SCREEN.blit(GAME_SPRITES['background'], (0, 0))
        for upperPipes, lowerPipes in zip(upperPipes, lowerPipes):
            SCREEN.blit(GAME_SPRITES['pipe'][0], (upperPipes['x'], upperPipes['x']))
            SCREEN.blit(GAME_SPRITES['pipe'][1], (lowerPipes['y'], lowerPipes['y']))


        SCREEN.blit(GAME_SPRITES['base'], (basex,GROUNDY))
        SCREEN.blit(GAME_SPRITES['player'], (playerx, playery))
        myDigits = [int(x) for x in list(str(score))]
        width = 0
        for digit in myDigits:
            width += GAME_SPRITES['numbers'][digit].get_width()
        Xoffset = (SCREENWIDTH - width)/2

        for digit in myDigits:
            SCREEN.blit(GAME_SPRITES['numbers'][digit], (Xoffset, SCREENHEIGHT*0.12))
            Xoffset += GAME_SPRITES['numbers'][digit].get_width()
        pygame.display.update()
        FPSCLOCK.tick(FPS)

def isCollide(playerx,playery,upperPipes,lowerPipes):
    if playery > GROUNDY - 25 or playery < 0:
        GAME_SOUNDS['hit'].play()
        return True

    for pipe in upperPipes:
        pipeheight = GAME_SPRITES['pipe'][0].get_height()
        if(playery < pipeheight + pipe['y'] and abs(playerx - pipe['x']) < GAME_SPRITES['pipe'][0].get_width()):
            GAME_SOUNDS['hit'].play()
            return True

    for pipe in lowerPipes:
        pass

def getRandomPipe():
    pipeheight = GAME_SPRITES['pipe'][0].get_height()
    offset = SCREENHEIGHT/3
    y2 = offset + random.randrange(0, int(SCREENHEIGHT - GAME_SPRITES['base'].get_height() - 1.2 * offset))
    pipeX = SCREENWIDTH + 10
    y1 = pipeheight - y2 + offset
    pipe = [
        {'x': pipeX, 'y': -y1},
        {'x': pipeX, 'y': y2}
    ]
    return pipe


if __name__ == "__main__":
    pygame.init()
    FPSCLOCK = pygame.time.Clock()
    pygame.display.set_caption('Flappy Bird by Vaidik')
    GAME_SPRITES['numbers'] = (
        pygame.image.load('Flappy Bird/Gallery/0 PNG.png').convert_alpha(),
        pygame.image.load('Flappy Bird/Gallery/1 PNG.png').convert_alpha(),
        pygame.image.load('Flappy Bird/Gallery/2 PNG.png').convert_alpha(),
        pygame.image.load('Flappy Bird/Gallery/3 PNG.png').convert_alpha(),
        pygame.image.load('Flappy Bird/Gallery/4 PNG.png').convert_alpha(),
        pygame.image.load('Flappy Bird/Gallery/5 PNG.png').convert_alpha(),
        pygame.image.load('Flappy Bird/Gallery/6 PNG.png').convert_alpha(),
        pygame.image.load('Flappy Bird/Gallery/7 PNG.png').convert_alpha(),
        pygame.image.load('Flappy Bird/Gallery/8 PNG.png').convert_alpha(),
        pygame.image.load('Flappy Bird/Gallery/9 PNG.png').convert_alpha()
    )

    GAME_SPRITES['message'] = pygame.image.load('Flappy Bird/Gallery/Flappy Bird Message.png').convert()
    GAME_SPRITES['base'] = pygame.image.load('Flappy Bird/Gallery/Flappy Bird Base.png').convert_alpha()
    GAME_SPRITES['pipe'] = (pygame.transform.rotate(pygame.image.load('Flappy Bird/Gallery/Flappy Bird Pipe.png').convert_alpha(), 180)
    )


    GAME_SOUNDS['die'] = pygame.mixer.Sound('Flappy Bird/Music Effects/Wooden Bat Hits Baseball Run.mp3')
    GAME_SOUNDS['point'] = pygame.mixer.Sound('Flappy Bird/Music Effects/Wood Rolling Short.mp3')
    GAME_SOUNDS['hit'] = pygame.mixer.Sound('Flappy Bird/Music Effects/Wood Rattle.mp3')
    GAME_SOUNDS['swoosh'] = pygame.mixer.Sound('Flappy Bird/Music Effects/Woodpecker.mp3')
    GAME_SOUNDS['wing'] = pygame.mixer.Sound('Flappy Bird/Music Effects/Swoosh.mp3')

    GAME_SPRITES['background'] = pygame.image.load(BACKGROUND).convert()
    GAME_SPRITES['player'] = pygame.image.load(PLAYER).convert_alpha()


    while True:
        welcomeScreen()
        mainGame()
