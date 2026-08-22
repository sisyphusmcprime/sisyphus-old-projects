
#-NECCESITIES-------------------------------------------------------*#
#-IMPORTS-------~#
import pygame

from random import randint, choice
#-INIT----------~#
pygame.init()

#-WINDOW-------#
display = pygame.display.set_mode((800, 400))

pygame.display.set_caption("RUNNER")

#-GAME CLASSES * METHODS---------------------------------------------*#
class __game__:
    
    #-CLASSES-------~#
    #-UI------------~#
    class __ui__:
        # ^ One-time assets
        # ? COLORS
        colors = {
                  'blue1': (140, 204, 188),
                  'blue2': (108, 196, 172), 
                  'blue3': (92, 148, 132)
                 }
        
        def transform(scalar, *object):
            for obj in object:
                pygame.transform.scale_by(obj, scalar)

        # ? TXT and IMGS
        class txt():
            # ^ One-time assets
            # ? FONTS
            font = pygame.font.Font('assets/font/font.ttf')
            
            def __new__(self, text, pos): 
                # * Formatting text. Ex. H E L L O   W O R L D

                # * ALL CAPS
                self.text = text.upper()
                # * Splitting into array to add spaces
                textConvArray = [*text]
                # * Rejoining them using spaces
                self.text = " ".join(textConvArray)

                # * Just rendering...
                self.text = self.font.render(text, False, __game__.__ui__.colors['blue3'])
                self.rect = self.text.get_rect(center = pos)

                return self.text, self.rect
        

        class img():

            def __new__(self, pth, **pos):
                # * Just rendering...
                self.img = pygame.image.load(pth).convert_alpha()
                self.pos = pos
                self.rect = self.img.get_rect(pos)

                return self.img, self.rect

        #---------------#

        # ? BUTTONS and SLIDERS
        class button():
            def __init__(self, rect):
                self.rect = rect
                self.clickVal = 0

            def press(self, var):
                if self.rect.collide_rect(pygame.mouse.get_pos()):
                    for event in pygame.event.get():
                        if event.type == pygame.MOUSEBUTTONDOWN: self.clickVal += 1
                        if event.type == pygame.MOUSEBUTTONUP: self.clickVal += 1
                        if self.clickVal == 2:
                            self.clickVal = 0
                            var = True
                else:
                    self.clickVal = 0
                    var = False

                return var

        class slider():
            def __init__(self, len, cenpos, sposx):
                self.slider = pygame.draw.aaline(display, __game__.__ui__.colors['blue3'], (cenpos.x - (len / 2), cenpos.y), (cenpos.x + (len / 2), cenpos.y))
                self.slider_rect = self.slider.get_rect()

                self.spos = (sposx, cenpos.y)
                self.handle =  pygame.draw.circle(display, __game__.__ui__.colors['blue1'], self.spos, 0.5)
                self.handle_outline = pygame.draw.circle(display, __game__.__ui__.colors['blue3'], self.spos, 0.8)

                def hold(self):
                    if self.slider_rect.collide_rect(pygame.mouse.get_pos()):
                        for event in pygame.event.get():
                            if event.type == pygame.MOUSEBUTTONDOWN: self.clickVal = True
                            if event.type == pygame.MOUSEBUTTONUP: self.clickVal = False
                            return self.clickVal
                        
                def determineHandlePos(self):
                    if self.hold():
                        self.spos = pygame.mouse.get_pos()

                def calcVal(self):
                    val = ((self.spos.x - (self.cenpos.x - (len / 2))) / len) * 100 # & percent = part / whole x 100; len(spos.x, min) / len * 100
                    __game__.__ui__.__game__.__ui__.txt(val, (self.spos.x, self.spos.y + 10))

                    return val
                
        #-UI FUNCTIONS-----#
        def outline(self):
            self.expandedRect = [
                                 [pygame.transform.scale_by(self.rect, 1.5), __game__.__ui__.colors['blue1']], 
                                 [pygame.transform.scale_by(self.rect, 2), __game__.__ui__.colors['blue3']]
                                ]

            for rect in self.expandedRect:
                for color in rect:
                    pygame.draw.rect(display, color, rect)

            self.rect = self.expandedRect[2]

    #~---------------~#

    #-PLAYER--------#
    class Player(pygame.sprite.Sprite):
        # ^ One time code

        # ? ANIMATION-RELATED
        playerAniIndex = 0
        playerAniIndexCheck = 0

        playerIdle = [pygame.image.load('assets/img/player/player_idle1.png').convert_alpha(), pygame.image.load('assets/img/player/player_idle2.png').convert_alpha(), pygame.image.load('assets/img/player/player_idle2.png').convert_alpha()]
        playerWalking = [pygame.image.load('assets/img/player/player_walk1.png').convert_alpha(), pygame.image.load('assets/img/player/player_walk2.png').convert_alpha(), pygame.image.load('assets/img/player/player_walk2.png').convert_alpha()]
        playerJump = pygame.image.load('assets/img/player/player_jump.png').convert_alpha()

        image = playerIdle[playerAniIndex] # * the idle frames are default
        rect = image.get_rect(bottomleft = (50, 300))

        def __init__(self):
            super().__init__() # ? INIT
            # * Jump values
            try:
                self.jump = self.jumpPrevious
            except:
                self.jump = False
            # & The reason I don't need a jump height is since this inverts, the player looks like he is jumping
            try:
                self.inc = self.incPrevious
            except:
                self.inc = 15

        def leap(self, gndRect):
            keys = pygame.key.get_pressed()
            if keys[pygame.K_SPACE] and self.rect.bottom == 300:
                self.jump = True
                self.triggerAnimation('jump')

            if self.jump:
                self.rect.bottom -= self.inc * 0.5
                self.inc -= 0.5

            if self.rect.colliderect(gndRect): 
                self.jump = False
                self.inc = 15
                self.triggerAnimation('walking')

            self.jumpPrevious = self.jump
            self.incPrevious = self.inc

        # ? ANIMATION-RELATED
        def triggerAnimation(self, type):
            if type == 'walking': self.image = self.playerWalking[self.playerAniIndex]
            if type == 'jump': self.image = self.playerJump
            if type == 'idle':  self.image = self.playerIdle[self.playerAniIndex]

        def animationState(self):
            if self.playerAniIndex > 1: 
                self.playerAniIndex = 0
                self.playerAniIndexCheck = 0
            else:
                self.playerAniIndexCheck += 0.05
                self.playerAniIndex = int(self.playerAniIndexCheck)
                
        def update(self, rect):
            self.leap(rect)
            self.animationState() 

    #-ENEMY---------#
    class Enemy(pygame.sprite.Sprite):
        def __init__(self, type):
            super().__init__() # ? INIT

            # * Animation-related
            self.enemyIndex = 0
            self.enemyIndexCheck = 0

            # * X val
            self.x = randint(900, 1300)

            # * Specifics
            if type == 'fly':
                self.fly = [pygame.image.load('assets/img/fly/fly1.png'), pygame.image.load('assets/img/fly/fly2.png'), pygame.image.load('assets/img/fly/fly2.png')]
                self.image = self.fly[self.enemyIndex]
                self.y = 200

            elif type == 'snail':
                self.snail = [pygame.image.load('assets/img/snail/snail1.png'), pygame.image.load('assets/img/snail/snail2.png'), pygame.image.load('assets/img/snail/snail2.png')]
                self.image = self.snail[self.enemyIndex]
                self.y = 300
            
            self.rect = self.image.get_rect(bottomleft = (self.x, self.y))
            
        def move(self): self.rect.x -= 5

        def animationState(self):
            if self.enemyIndex > 1: 
                self.enemyIndex = 0
            else: 
                self.enemyIndex += 0.5
                self.enemyIndex = int(self.enemyIndex)

        def destroy(self): 
            if self.x <= 300: self.kill()

        def update(self):
            self.animationState()
            self.move()
            self.destroy()

#-MY GOD; THE ACTUAL GAME!--------------------------------------------*#
print("here")
#-ASSETS-------#
# ^ REPETITIVE PARTS
# ? Class shortens
__ui__ = __game__.__ui__

# ? File shortens
imgFile = 'assets/img/'
()
# ^ MAIN GAME
# ? Enemy
enemy = pygame.sprite.Group()
enemyTimer = pygame.USEREVENT + 1
pygame.time.set_timer(enemyTimer, randint(1000, 5000))

# ? Player
player = pygame.sprite.GroupSingle()
player.add(__game__.Player())

# ? BG
gnd, gndRect = __ui__.img('assets/img/bg/ground.png', bottom = (400, 200))
sky, skyRect = __ui__.img('assets/img/bg/sky.png', top = (400, 400))

# ? SCORE 
time = pygame.time.get_ticks() # TODO TEMP - MOVING TO MENU

print("now here")

# ^ GAMEMODES
# ? Gamemodes
maingame = True
gameover = False

menu = True
settings = False

#-MAIN LOOP----#
if __name__ == '__main__':
    while True:
        # ^ EVENT LOOP
        for event in pygame.event.get():
            # ! DO NOT EDIT! THIS IS FOR QUITTING!
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            # ? MAIN GAME EVENTS
            if event.type == enemyTimer:
                enemy.add(__game__.Enemy(choice(['snail', 'fly'])))

        # ^ GAME LOOP
        if maingame and gameover == False:
            
            # ? LOADING THE BACKGROUND
            print("bob")

            display.blit(gnd, gndRect)
            display.blit(sky, skyRect)

            # ? PLAYER
            player.draw(display)
            player.update(gndRect)

            # ? ENEMY
            enemy.draw(display)
            enemy.update()

            # ? SCORE MESSAGE 
            # * Calcs the time in-game
            scr = int(pygame.time.get_ticks() - time)
            scrMsg, scrMsgRect = __ui__.txt(f'Points: {scr}', (400, 50))


        pygame.display.update()
        # ^ GAME OVER
