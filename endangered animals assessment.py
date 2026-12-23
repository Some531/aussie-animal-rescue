#Endangered animals assessment
#Swornim Khatiwada
#2/2/23 -9/3/23


#Planning
#What will my game have?
#A good looking menu with information, play, exit, and credits
#3 levels with games matching the actual endangered animal: golden bandicoot
#1st level: introduction level with babies, vertical moving cats, player, and health bar.
#2nd level: 1 baby, buttons and cages, horizontally moving foxes, players, and health bar.
#3rd level: hahaha dont worry

import pygame as pg

# Define some colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 153, 51)
RED = (240,28,36)
BLUE = (8,164,236)
darkblue = (132, 209, 209)
ORANGE = (255,135,0)
YELLOW = (255,219,0)
pg.init()
 
# Set the width and height of the screen [width, height]
w_width = 1050
w_height = 700
size = (w_width, w_height)
screen = pg.display.set_mode(size)


#Fonts
menu_options_font = pg.font.SysFont('Calibri', 36, True, False)
info_font = pg.font.SysFont('Calibri', 28, True, False)
title_font = pg.font.SysFont('Calibri', 62, True, False)
score_font = pg.font.SysFont('Calibri', 110, True, False)
level_font = pg.font.SysFont('Calibri', 150, True, False)

clock = pg.time.Clock()

#Sprites
backgroundIMG = pg.image.load("background menu.png")
background = pg.transform.scale(backgroundIMG, (1050,800))
buttonIMG = pg.image.load("button.png")
b_utton = pg.transform.scale(buttonIMG, (40,40))
bluebuttonIMG = pg.image.load("blue_button.png")
blueb_utton = pg.transform.scale(bluebuttonIMG, (40,40))
red_cageIMG = pg.image.load("red_cage.png")
redcage = pg.transform.scale(red_cageIMG, (60,60))
blue_cageIMG = pg.image.load("blue_cage.png")
bluecage = pg.transform.scale(blue_cageIMG, (60,60))

golden_bandicootIMG = pg.image.load("golden_bandicoot.png")
biggoldbandiccot = pg.transform.scale(golden_bandicootIMG, (500,340))
gb_playerIMG = pg.image.load("gb_player.png")
gb_player = pg.transform.scale(gb_playerIMG, (75,32))
gb_baby = pg.transform.scale(gb_playerIMG, (30,13))
wild_gb1IMG = pg.image.load("wild_gb.png")
wild_gb = pg.transform.scale(wild_gb1IMG, (260,195))
wild_gb2IMG = pg.image.load("wild_gb2.png")
wild_gb2 = pg.transform.scale(wild_gb2IMG, (260,195))
family_gbIMG = pg.image.load("family_bandicoot.jpg")
family_gb = pg.transform.scale(family_gbIMG, (360,240))


catIMG = pg.image.load("cat.png")
cat = pg.transform.scale(catIMG, (130,64))
lockIMG = pg.image.load("lock.jpg")
lock = pg.transform.scale(lockIMG, (150,150))
tickIMG = pg.image.load("tick.jpg")
tick = pg.transform.scale(tickIMG, (150,150))
need_key = pg.image.load("need_key.jpg")
backdropIMG = pg.image.load("background.png")
backdrop = pg.transform.scale(backdropIMG, (1050,800))
foxwalk = pg.image.load("fox_walk.png")
foxsprint = pg.image.load("fox_sprint.png")
foxgallop = pg.image.load("fox_gallop.png")
foxgallop_2 = pg.image.load("fox_gallop_2.png")
deathscreen = pg.image.load("death_screen.jpg")
rspcaIMG = pg.image.load("rspca.jpg")
rspca = pg.transform.scale(rspcaIMG, (300,200))
firstaidIMG = pg.image.load("firstaidkit.png")
firstaidkit = pg.transform.scale(firstaidIMG, (50,50))
snakeIMG = pg.image.load("snake.png")
snake = pg.transform.scale(snakeIMG, (100,100))
keyinv = []

objects = []
babies = []
buttons1 = []
buttons2 = []
enemies = []
healer = []
total_time = 0

pg.display.set_caption("AUSSIE ANIMAL RESCUE")

class Object(pg.sprite.Sprite):
    def __init__(self, x, y, width, height, image):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.image = image
        self.velocity = [0, 0]
        self.collider = [width, height]

        objects.append(self)
       
    def kill(self):
        pg.sprite.Sprite.kill(self)

    def draw(self):
        screen.blit(self.image, (self.x, self.y))

    def update(self):
        self.x += self.velocity[0]
        self.y += self.velocity[1]
        self.draw()
    def get_center(self):
        return self.x + self.width / 2, self.y + self.height / 2


class Player(Object):
    def __init__(self, x, y, width, height, speed):
        super().__init__(x, y, width, height, None)
        self.speed = speed
        self.direction = 0
        self.flipX = False
        self.currenth = 287
        self.maxh = 300
        self.hbarlength = 400
        self.hratio = self.maxh / self.hbarlength
        self.rect = pg.Rect(self.x, self.y, self.width, self.height)


    def basich(self):
        pg.draw.rect(screen, WHITE, (725,5, self.maxh, 35), (3))        
        pg.draw.rect(screen, RED, (732,12, self.currenth, 21))

    def change_direction(self):
        if self.velocity[0] < 0:
            self.direction = 1
            self.flipX = True
        elif self.velocity[0] > 0:
            self.direction = 1
            self.flipX = False
        elif self.velocity[1] > 0:
            self.direction = 0
        elif self.velocity[1] < 0:
            self.direction = 2

    def draw(self):
        self.change_direction()
        self.basich()

        image = gb_player
       
        image = pg.transform.flip(image, self.flipX, False)
        screen.blit(image, (self.x, self.y))

    def update(self):
        if self.x >975:
            self.x -= 4
        elif self.x <=0:
            self.x += 4
        elif self.y > 668:
            self.y -= 4
        elif self.y <=50:
            self.y += 4

        self.x += self.velocity[0] * self.speed
        self.y += self.velocity[1] * self.speed
        self.draw()

class baby(Object):
    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height, None)
        babies.append(self)
       
    def draw(self):
        screen.blit(gb_baby,(self.x, self.y))

    def update(self):
        self.draw()
class medbox(Object):
    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height, None)
        healer.append(self)

    def draw(self):
        screen.blit(firstaidkit,(self.x, self.y))

    def update(self):
        self.draw()

class button1(Object):
    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height, None)
        buttons1.append(self)
       
    def draw(self):
        screen.blit(b_utton,(self.x, self.y))

    def update(self):
        self.draw()       
class button2(Object):
    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height, None)
        buttons2.append(self)
       
    def draw(self):
        screen.blit(blueb_utton,(self.x, self.y))

    def update(self):
        self.draw()       

class Enemy(Object):
    def __init__(self, x, y, width, height, image):
        super().__init__(x, y, width, height, None)
        enemies.append(self)


class y_cat(Enemy):
    def __init__(self, x, y, width, height, speed):
        super().__init__(x, y, width, height, None)
        self.speed = speed
        self.velocity[1] = 1
       

    def draw(self):
        image = cat
        screen.blit(image, (self.x, self.y))

    def update(self):
        if self.y >636:
            self.speed = self.speed *-1
            self.y -=1
        elif self.y <=50:
            self.speed = self.speed *-1
            self.y +=1
        self.y += self.velocity[1] * self.speed
           
        self.draw()
       
class x_fox(Enemy):

    def __init__(self, x, y, width, height, speed, start, end, velocity):
        super().__init__(x, y, width, height, None)
        self.fox = [pg.transform.flip(foxwalk, True, False), pg.transform.flip(foxsprint, True, False), pg.transform.flip(foxgallop, True, False), pg.transform.flip(foxgallop_2, True, False)]
        self.speed = speed
        self.start = start
        self.end = end
        self.velocity[0] = velocity
        self.current_sprite = 0
        right = False
        self.image = self.fox[(self.current_sprite//8)]

    def draw(self):
        self.move()
        sprites = self.fox
        if self.velocity[0] == -1:
            right = False
            self.image = sprites[(self.current_sprite//8)]
        else:
            right = True
            self.image = sprites[(self.current_sprite//8)]
        self.current_sprite = (self.current_sprite + 1) % (len(sprites) * 4)
        if right:
            self.image = pg.transform.flip(self.image, True, False)
        screen.blit(self.image, (self.x, self.y))

    def move(self):
        if self.x > self.end:
            self.velocity[0] =  -1
        if self.x < self.start:
            self.velocity[0] =  1
        self.x += self.speed * self.velocity[0]

class python(Enemy):

    def __init__(self, x, y, width, height, speed):
        super().__init__(x, y, width, height, None)
        self.speed = speed
        self.velocity[0] = -1
        self.velocity[1] = 1
        self.image = snake

    def draw(self):
        self.move()
        screen.blit(self.image, (self.x, self.y))

    def move(self):
        if self.x < 0:
            self.velocity[0] =  1
            self.image = self.image = pg.transform.flip(self.image, True, False)
        if self.x > 950:
            self.velocity[0] =  -1
            self.image = self.image = pg.transform.flip(self.image, True, False)
        if self.y >600:
            self.velocity[1] =  -1
            self.image = self.image = pg.transform.flip(self.image, False, True)
        elif self.y <=50:
            self.velocity[1] =  1
            self.image = self.image = pg.transform.flip(self.image, False, True)

        self.x += self.speed * self.velocity[0]
        self.y += self.speed * self.velocity[1] 


def check_collisions(obj1, obj2):
    x1, y1 = obj1.get_center()
    x2, y2 = obj2.get_center()
    if x1 + obj1.collider[0] / 2 > x2 - obj2.collider[0] / 2 and x1 - obj1.collider[0] / 2 < x2 + obj2.collider[0] / 2:
        return y1 + obj1.collider[1] / 2 > y2 - obj2.collider[1] / 2 and y1 - obj1.collider[1] / 2 < y2 + obj2.collider[1] / 2
    return False


    
player_input = {"left": False, "right": False, "up": False, "down": False}

def check_input(key, value):
    if key == pg.K_a:
        player_input["left"] = value
    elif key == pg.K_d:
        player_input["right"] = value
    elif key == pg.K_w:
        player_input["up"] = value
    elif key == pg.K_s:
        player_input["down"] = value
    

def gameMenu():

    #Global menuSelect must be stated at the beginning of each function,
    #each function needs to be told that the global variable is being used
    #if global is not stated the function will use its own instance of menuSelect
    global menuSelect
   

    menu = True

    while menu:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                quit()

            if event.type == pg.KEYDOWN:
                if event.key == pg.K_q:
                    pg.quit()
                    quit()
                if event.key == pg.K_3:
                    menu = False
                    menuSelect = 2
                if event.key == pg.K_2:
                    menu = False
                    menuSelect = 1
                if event.key == pg.K_1:
                    menu = False
                    menuSelect = 3
                if event.key == pg.K_4:
                    pg.quit()
                    quit()

            if event.type == pg.MOUSEBUTTONDOWN:
                if event.button == 1:
                    pos = pg.mouse.get_pos()
                    if playrect.collidepoint(pos):
                        menu = False
                        menuSelect = 3
                    if inforect.collidepoint(pos):
                        menu = False
                        menuSelect = 1
                    if donaterect.collidepoint(pos):
                        menu = False
                        menuSelect = 2
                    if exitrect.collidepoint(pos):
                        menu = False
                        menuSelect = 9
                                           
        screen.blit(background, (0,0))

        #Game menu rectangles
        pg.draw.rect(screen, BLACK, [40,565,220,100])
        pg.draw.rect(screen, BLACK, [290,565,220,100])
        pg.draw.rect(screen, BLACK, [540,565,220,100])
        pg.draw.rect(screen, BLACK, [790,565,220,100])
        playrect = pg.draw.rect(screen, WHITE, [40,565,220,100],6)
        inforect = pg.draw.rect(screen, WHITE, [290,565,220,100],6)
        donaterect = pg.draw.rect(screen, WHITE, [540,565,220,100],6)
        exitrect = pg.draw.rect(screen, WHITE, [790,565,220,100],6)
       
        pg.draw.rect(screen, YELLOW, [241,25,569,100])
       
        #Game menu text
        title_text = title_font.render("Aussie Animal Rescue", True, ORANGE)
        text = menu_options_font.render("PLAY", True, WHITE)
        text2 = menu_options_font.render("INFO", True, WHITE)
        text3 = menu_options_font.render("TOP SCORES", True, WHITE)
        text4 = menu_options_font.render("EXIT", True, WHITE)
        # --- Go ahead and update the screen with what we've drawn.
        screen.blit(title_text, [246,55])
        screen.blit(text, [116, 600])
        screen.blit(text2, [366, 600])
        screen.blit(text3, [558, 600])
        screen.blit(text4, [866, 600])

        pg.display.flip()
 
        # --- Limit to 60 frames per second
        clock.tick(60)

def information():

    global menuSelect

    info = True

    while info:

        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                quit()

            if event.type == pg.KEYDOWN:
                if event.key == pg.K_b:
                    info = False
                    menuSelect = 0
                if event.key == pg.K_q:
                    pg.quit()
                    quit()
            if event.type == pg.MOUSEBUTTONDOWN:
                if event.button == 1:
                    pos = pg.mouse.get_pos()
                    if back_rect.collidepoint(pos):
                        info = False
                        menuSelect = 0
   
        screen.blit(background, (0,0))
        pg.draw.rect(screen, YELLOW, [241,25,569,100])        
        pg.draw.rect(screen, BLACK, [40,280,680,400])
        pg.draw.rect(screen, WHITE, [40,280,680,400], (4))
        back_rect = pg.draw.rect(screen, BLACK, [25,25,125,65])
        pg.draw.rect(screen, WHITE, [25,25,125,65],(5))
        back = menu_options_font.render("BACK", True, WHITE)
        title_text = title_font.render("Information", True, ORANGE)
        infotext1 = info_font.render("This informational game was made to spread awareness", True, WHITE)
        infotext2 = info_font.render("of the unfortunate problem of native mammal extinction", True, WHITE)
        infotext3 = info_font.render("in Australia. The target age of this program is 16-30", True, WHITE)
        infotext4 = info_font.render("year olds, however all ages are welcome to learn.", True, WHITE)
        info_text1 = info_font.render("The golden bandicoot (scientific name: Isoodon auratus)", True, WHITE)
        info_text2 = info_font.render("is a short-nosed animal native to Australia. It's a ", True, WHITE)
        info_text3 = info_font.render("ground-dwelling marsupial that is generally nocturnal ", True, WHITE)
        info_text4 = info_font.render("and solitary. It is distinguished from other bandicoots", True, WHITE)
        info_text5 = info_font.render("with its golden-brown fur and stiff long guard hairs. ", True, WHITE)
        info_text6 = info_font.render("It’s an endangered animal because of predators such as", True, WHITE)
        info_text7 = info_font.render("ferals cats, feral foxes, and native pythons.", True, WHITE)

        screen.blit(title_text, [367,55])
        screen.blit(infotext1,(48,290))
        screen.blit(infotext2,(48,322))
        screen.blit(infotext3,(48,354))
        screen.blit(infotext4,(48,386))
        screen.blit(info_text1,(48,448))
        screen.blit(info_text2,(48,480))
        screen.blit(info_text3,(48,512))
        screen.blit(info_text4,(48,544))
        screen.blit(info_text5,(48,576))
        screen.blit(info_text6,(48,608))
        screen.blit(info_text7,(48,640))
        screen.blit(back, (44,42))
        screen.blit(wild_gb, (760,275))
        screen.blit(wild_gb2, (760,490))
        pg.draw.rect(screen, WHITE, [760,275,260,195], (4))
        pg.draw.rect(screen, WHITE, [760,490,260,195], (4))
       
        pg.display.flip()
     
        # --- Limit to 60 frames per second
        clock.tick(60)


def donate():

    global menuSelect

    donate_value = 0

    donation = True
    thanks = 0
    timer = 0
    while donation:

        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                quit()

            if event.type == pg.KEYDOWN:
                if event.key == pg.K_b:
                    donation = False
                    menuSelect = 0
                if event.key == pg.K_q:
                    pg.quit()
                    quit()
            if event.type == pg.MOUSEBUTTONDOWN:
                if event.button == 1:
                    pos = pg.mouse.get_pos()
                    if back_rect.collidepoint(pos):
                        donation = False
                        menuSelect = 0
                    if add_1.collidepoint(pos):
                        donate_value += 1
                    if add_5.collidepoint(pos):
                        donate_value += 5
                    if add_20.collidepoint(pos):
                        donate_value += 20
                    if add_100.collidepoint(pos):
                        donate_value += 100
                    if reset_value.collidepoint(pos):
                        donate_value = 0
                    if enter_value.collidepoint(pos)and donate_value >= 1:
                        thanks = 1

        screen.blit(background, (0,0))
        pg.draw.rect(screen, BLACK, [615,435,400,240])
        pg.draw.rect(screen, WHITE, [615,435,400,240],(4))
        pg.draw.rect(screen, BLACK, [40,180,400,500])
        pg.draw.rect(screen, WHITE, [40,180,400,500],(4))
        pg.draw.rect(screen, WHITE, [40,180,400,72],(4))
        add_1 = pg.draw.rect(screen, WHITE, [70,300,340,50],(4))
        add_5 = pg.draw.rect(screen, WHITE, [70,370,340,50],(4))
        add_20 = pg.draw.rect(screen, WHITE, [70,440,340,50],(4))
        add_100 = pg.draw.rect(screen, WHITE, [70,510,340,50],(4))
        reset_value = pg.draw.rect(screen, WHITE, [70,580,160,70],(4))
        enter_value = pg.draw.rect(screen, WHITE, [250,580,160,70],(4))
        donate1 = info_font.render("Add $1 to your donation", True, WHITE)
        donate5 = info_font.render("Add $5 to your donation", True, WHITE)
        donate20 = info_font.render("Add $20 to your donation", True, WHITE)
        donate100 = info_font.render("Add $100 to your donation", True, WHITE)
        donatelimit = info_font.render("(Limit of $999)", True, WHITE)
        screen.blit(donate1,(98,310))
        screen.blit(donate5,(98,380))
        screen.blit(donate20,(95,450))
        screen.blit(donate100,(92,520))
        screen.blit(donatelimit,(155,260))


        pg.draw.rect(screen, YELLOW, [241,25,569,100])        
        back_rect = pg.draw.rect(screen, BLACK, [25,25,125,65])
        pg.draw.rect(screen, WHITE, [25,25,125,65],(5))
        title_text = title_font.render("Donate", True, ORANGE)
        back = menu_options_font.render("BACK", True, WHITE)
        infotext1 = info_font.render("This program is sponsored by the", True, WHITE)
        infotext2 = info_font.render("   RSPCA federation. The RSPCA, ", True, WHITE)
        infotext3 = info_font.render(" also known as the Royal Society ", True, WHITE)
        infotext4 = info_font.render("    for the Prevention of Cruelty ", True, WHITE)
        infotext5 = info_font.render("    to Animals, provides services", True, WHITE)
        infotext6 = info_font.render("   regarding health care, safety, ", True, WHITE)
        infotext7 = info_font.render("     and protection of animals.", True, WHITE)
        enter = menu_options_font.render(" ENTER", True, WHITE)
        reset = menu_options_font.render(" DELETE", True, WHITE)

        screen.blit(infotext1,(625,450))
        screen.blit(infotext2,(625,480))
        screen.blit(infotext3,(625,510))
        screen.blit(infotext4,(625,540))
        screen.blit(infotext5,(625,570))
        screen.blit(infotext6,(625,600))
        screen.blit(infotext7,(625,630))
       
        screen.blit(enter,(270, 600))
        screen.blit(reset,(90, 600))
       
        screen.blit(title_text, [417,55])
        screen.blit(back, [44,42])
        screen.blit(rspca, (655,200))
        if donate_value > 999:
            thanks = 2
        if thanks == 0:
            donate = title_font.render(f" Donate: ${donate_value}", True, WHITE)
        elif thanks == 1:
            if timer == 0:
                timer = 91
            elif timer > 1:
                donate = title_font.render("   Thank You!", True, WHITE)
                timer -= 1
            elif timer == 1:
                thanks = 0
                timer = 0
            donate_value = 0
        elif thanks == 2:
            if timer == 0:
                timer = 91
            elif timer > 1:
                donate = title_font.render("        Error", True, WHITE)
                timer -= 1
            elif timer == 1:
                thanks = 0
                timer = 0
            donate_value = 0
        screen.blit(donate,(60, 190))
       
        pg.display.update()
     
        # --- Limit to 60 frames per second
        clock.tick(60)



def level_selection():

    global menuSelect
    objects.clear()
    u_need_key = 0

    goldbandicoot = True

    while goldbandicoot:

        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                quit()
            if event.type == pg.MOUSEBUTTONDOWN:
                if event.button == 1:
                    pos = pg.mouse.get_pos()
                    if back_rect.collidepoint(pos):
                        goldbandicoot = False
                        menuSelect = 0
                    if lvl_one_rect.collidepoint(pos):
                        goldbandicoot = False
                        menuSelect = 4
                    if lvl_two_rect.collidepoint(pos):
                        if "onedone" in keyinv:
                            goldbandicoot = False
                            menuSelect = 5
                        else:
                            u_need_key = 1
                    if lvl_three_rect.collidepoint(pos):
                        if "twodone" in keyinv:
                            goldbandicoot = False
                            menuSelect = 6
                        else:
                            u_need_key = 1

            if event.type == pg.KEYDOWN:
                if event.key == pg.K_b:
                    goldbandicoot = False
                    menu = True
                    menuSelect = 0
                if event.key == pg.K_q:
                    pg.quit()
                    quit()

        screen.blit(background, (0,0))
        pg.draw.rect(screen, YELLOW, [241,25,569,100])        
        screen.blit(biggoldbandiccot, (0,370))
        lvl_one_rect = pg.draw.rect(screen, BLACK, [525,525,150,150])
        lvl_two_rect = pg.draw.rect(screen, BLACK, [705,525,150,150])
        lvl_three_rect = pg.draw.rect(screen, BLACK, [885,525,150,150])
        back_rect = pg.draw.rect(screen, BLACK, [25,25,125,65])
        pg.draw.rect(screen, WHITE, [25,25,125,65],(5))
        pg.draw.rect(screen, BLACK, [550,220,460,270])
        pg.draw.rect(screen, WHITE, [550,220,460,270],(5))
        title_text = title_font.render("Level Selection", True, ORANGE)
        text = level_font.render("1", True, WHITE)
        text1 = level_font.render("2", True, WHITE)
        text2 = level_font.render("3", True, WHITE)
        text3 = menu_options_font.render("BACK", True, WHITE)
        instructions = menu_options_font.render("Instructions:", True, WHITE)
        instructions2 = info_font.render("Use WASD keys to move around.", True, WHITE)
        instructions3 = info_font.render("Rescue the baby golden bandicoots.", True, WHITE)
        instructions4 = info_font.render("Avoid predators; they deal damage.", True, WHITE)
        instructions5 = info_font.render("Step on buttons to open cages.", True, WHITE)
        instructions6 = info_font.render("Running out of time means you die.", True, WHITE)    
        instructions7 = info_font.render("And most importantly, have fun!", True, WHITE)    
        screen.blit(title_text, [347,55])
        screen.blit(text, [565,535])      
        screen.blit(text1, [745,535])      
        screen.blit(text2, [925,535])      
        screen.blit(text3, [44,42])
        screen.blit(instructions, [685,240])      
        screen.blit(instructions2, [597,295])      
        screen.blit(instructions3, [577,325])      
        screen.blit(instructions4, [580,355])      
        screen.blit(instructions5, [603,385])      
        screen.blit(instructions6, [580,415])
        screen.blit(instructions7, [589,445])
        
        if "threedone" in keyinv:
            screen.blit(tick,(525,525))
            screen.blit(tick,(705,525))
            screen.blit(tick,(885,525))
        elif "twodone" in keyinv:
            screen.blit(tick,(525,525))
            screen.blit(tick,(705,525))
        elif "onedone" in keyinv:
            screen.blit(tick,(525,525))
            screen.blit(lock,(885,525))            
        else:
            screen.blit(lock,(705,525))
            screen.blit(lock,(885,525))            
        pg.draw.rect(screen, WHITE, [525,525,150,150],(5))
        pg.draw.rect(screen, WHITE, [705,525,150,150],(5))
        pg.draw.rect(screen, WHITE, [885,525,150,150],(5))

        if u_need_key == 1:
            screen.blit(need_key,(370,220))
            need_key_close = pg.Rect(718,220,49,49)
            if need_key_close.collidepoint(pos):
                u_need_key = 2
        elif u_need_key == 2:
            del need_key_close
            u_need_key = 0
        else:
            pass
        pg.display.update()

        # --- Limit to 60 frames per second
        clock.tick(60)

def game_1():

    global menuSelect, total_time
    counter, timetext = 10, "10".rjust(3)
    n_babies = 0
    max_babies = 4
    player_input["left"] = False
    player_input["right"] = False
    player_input["up"] = False
    player_input["down"] = False

    player = Player(10, 320, 75, 32, 4)
    baby(225, 70, 30, 13)
    baby(425, 650, 30, 13)
    baby(625, 70, 30, 13)
    baby(825, 650, 30, 13)
    y_cat(175, 50, 130, 64, 7)
    y_cat(375, 630, 130, 64, 7)
    y_cat(575, 50, 130, 64, 7)
    y_cat(775, 630, 130, 64, 7)
    pg.time.set_timer(pg.USEREVENT, 1000)
   
    game1 = True
    dead = False

    while game1:

        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                quit()

            if event.type == pg.KEYDOWN:
                check_input(event.key, True)
                if event.key == pg.K_b:
                    game1 = False
                    menuSelect = 3
                if event.key == pg.K_q:
                    pg.quit()
                    quit()
            if event.type == pg.KEYUP:
                check_input(event.key, False)

            if event.type == pg.USEREVENT: 
                counter -= 1
                total_time += 1
                if counter > 0:
                    timetext = str(counter).rjust(3)
                else:
                    dead = True

        for b in babies:
            if check_collisions(b, player) and b in objects:
                n_babies += 1
                objects.remove(b)
                babies.remove(b)
        for e in enemies:
            if check_collisions(e, player) and e in objects:
                player.currenth -= 4

        if dead:
            game1 = False
            menuSelect = 7

        if player.currenth <= 0:
            game1 = False
            menuSelect = 7
        if n_babies == max_babies:
            keyinv.append("onedone")
            game1 = False
            menuSelect = 3
       
        playerrect = pg.Rect(player.x, player.y, player.width, player.height)
        screen.blit(backdrop, (0,0))
        pg.draw.rect(screen, BLACK, (0, 0, 1050, 45))
        pg.draw.rect(screen, WHITE, (0, 0, 1050, 45), (3))
        lvltext = menu_options_font.render((f"Time:{timetext}  Level: 1    Babies Rescued: {n_babies}/{max_babies}   Health:"), True, WHITE)
        screen.blit(lvltext, (5,5))

        player.velocity[0] = player_input["right"] - player_input["left"]
        player.velocity[1] = player_input["down"] - player_input["up"]

        
        for obj in objects:
            obj.update()
            
        pg.display.update()
     
        # --- Limit to 60 frames per second
        clock.tick(60)


def game_2():
    global menuSelect, total_time
    counter, timetext = 20, "20".rjust(3)
    n_babies = 0
    max_babies = 1
    player_input["left"] = False
    player_input["right"] = False
    player_input["up"] = False
    player_input["down"] = False
    blue_toggled = False
    red_toggled = False
    baby(1000, 80, 30, 13)
    button1(998, 650, 40, 40)
    button2(0, 60, 40, 40)
    player = Player(550, 600, 75, 32, 4)
    x_fox(220, 50, 200, 125, 8, 70, 800, -1)
    x_fox(440, 170, 200, 125, 8, 0, 920, -1)
    x_fox(660, 290, 200, 125, 8, 0, 920, -1)
    x_fox(880, 410, 200, 125, 8, 0, 920, -1)
    x_fox(880, 50, 200, 125, 8, 70, 800, 1)
    x_fox(660, 170, 200, 125, 8, 0, 920, 1)
    x_fox(440, 290, 200, 125, 8, 0, 920, 1)
    x_fox(220, 410, 200, 125, 8, 0, 920, 1)
    playerrect = player.rect
    pg.time.set_timer(pg.USEREVENT, 1000)

    game2 = True
    dead = False

    while game2:

        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                quit()

            if event.type == pg.KEYDOWN:
                check_input(event.key, True)
                if event.key == pg.K_b:
                    game2 = False
                    menuSelect = 3

                if event.key == pg.K_q:
                    pg.quit()
                    quit()
            if event.type == pg.KEYUP:
                check_input(event.key, False)

            if event.type == pg.USEREVENT: 
                counter -= 1
                total_time += 1
                if counter > 0:
                    timetext = str(counter).rjust(3)
                else:
                    dead = True

        for b in babies:
            if check_collisions(b, player) and b in objects:
                n_babies += 1
                objects.remove(b)
                babies.remove(b)
        for e in enemies:
            if check_collisions(e, player) and e in objects:
                player.currenth -= 3

        if dead:
            counter, timetext = 5, "5".rjust(3)
            game2 = False
            menuSelect = 7
         
        if player.currenth <= 0:
            game2 = False
            menuSelect = 7
        if n_babies == max_babies:
            keyinv.append("twodone")
            game2 = False
            menuSelect = 3
       
        playerrect = pg.Rect(player.x, player.y, player.width, player.height)
        screen.blit(backdrop, (0,0))
        pg.draw.rect(screen, BLACK, (0, 0, 1050, 45))
        pg.draw.rect(screen, WHITE, (0, 0, 1050, 45), (3))
        lvltext = menu_options_font.render((f"Time:{timetext}  Level: 2    Babies Rescued: {n_babies}/{max_babies}   Health:"), True, WHITE)
        screen.blit(lvltext, (5,5))
        screen.blit(blueb_utton,(0,60))
        screen.blit(b_utton,(998,650))

        player.velocity[0] = player_input["right"] - player_input["left"]
        player.velocity[1] = player_input["down"] - player_input["up"]


        for obj in objects:
            obj.update()

        for b in buttons1:
            if check_collisions(b, player) and b in objects:
                objects.remove(b)
                buttons1.remove(b)
                red_toggled = not red_toggled

        if not red_toggled:
            screen.blit(redcage, (990, 50))
            rect_r_cage = pg.Rect(990,50,60,60)
            if playerrect.colliderect(rect_r_cage):
                if playerrect.right >= 990 and playerrect.right <= 1000:
                    player.x = player.x -4
                if playerrect.top <= 110 and playerrect.top >= 105:
                    player.y = player.y + 4
            
        for b in buttons2:
            if check_collisions(b, player) and b in objects:
                objects.remove(b)
                buttons2.remove(b)
                blue_toggled = not blue_toggled

        if not blue_toggled:
            screen.blit(bluecage, (990, 640))
            rect_b_cage = pg.Rect(990,640,60,60)
            if playerrect.colliderect(rect_b_cage):
                if playerrect.right >= 990 and playerrect.right <= 1000:
                    player.x = player.x -4
                if playerrect.bottom >= 640 and playerrect.bottom <= 645:
                    player.y = player.y -4
           
        pg.display.update()
     
        # --- Limit to 60 frames per second
        clock.tick(60)
       
def game_3():

    global menuSelect, total_time
    counter, timetext = 50, "50".rjust(3)
    max_babies = 6
    player_input["left"] = False
    player_input["right"] = False
    player_input["up"] = False
    player_input["down"] = False
    player = Player(10, 600, 75, 32, 4)
    medbox(200, 400, 75,75)
    medbox(700, 200, 75,75)
    button1(998, 650, 40, 40)
    button2(0, 60, 40, 40)
    baby(1000, 70, 30, 13)
    baby(525, 60, 30, 13)
    baby(664, 500, 30, 13)
    baby(800, 300, 30, 13)
    baby(364, 300, 30, 13)
    baby(200, 500, 30, 13)
    y_cat(175, 50, 130, 64, 7)
    y_cat(375, 630, 130, 64, 7)
    y_cat(575, 50, 130, 64, 7)
    y_cat(775, 630, 130, 64, 7)
    x_fox(0, 50, 200, 125, 6, 0, 850, 1)
    x_fox(660, 170, 200, 125, 6, 0, 850,-1)
    x_fox(660, 290, 200, 125, 6, 0, 850, 1)
    x_fox(440, 410, 200, 125, 6, 0, 850, -1)
    x_fox(220, 530, 200, 125, 6, 110, 850, -1)
    python(700, 350, 100,100, 4)
    python(0, 350, 100,100, 4)
    n_babies = 0
    blue_toggled = False
    red_toggled = False
    dead = False
    playerrect = player.rect
    pg.time.set_timer(pg.USEREVENT, 1000)

    game3 = True

    while game3:

        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                quit()

            if event.type == pg.KEYDOWN:
                check_input(event.key, True)
                if event.key == pg.K_b:
                    game3 = False
                    menuSelect = 3

                if event.key == pg.K_q:
                    pg.quit()
                    quit()
            if event.type == pg.KEYUP:
                check_input(event.key, False)

            if event.type == pg.USEREVENT: 
                counter -= 1
                total_time += 1
                if counter > 0:
                    timetext = str(counter).rjust(3)
                else:
                    dead = True

        for h in healer:
            if check_collisions(h, player) and h in objects:
                player.currenth = player.maxh
                objects.remove(h)
                healer.remove(h)
                
        for b in babies:
            if check_collisions(b, player) and b in objects:
                n_babies += 1
                objects.remove(b)
                babies.remove(b)
                
        for e in enemies:
            if check_collisions(e, player) and e in objects:
                player.currenth -= 4
                
        if player.currenth <= 0:
            dead = True
        if n_babies == max_babies:
            keyinv.append("threedone")
            game3 = False
            menuSelect = 8
        if dead:
            game3 = False
            menuSelect = 7
        playerrect = pg.Rect(player.x, player.y, player.width, player.height)
        screen.blit(backdrop, (0,0))
        pg.draw.rect(screen, BLACK, (0, 0, 1050, 45))
        pg.draw.rect(screen, WHITE, (0, 0, 1050, 45), (3))
        lvltext = menu_options_font.render((f"Time:{timetext}  Level: 3    Babies Rescued: {n_babies}/{max_babies}   Health:"), True, WHITE)
        screen.blit(lvltext, (5,5))

        player.velocity[0] = player_input["right"] - player_input["left"]
        player.velocity[1] = player_input["down"] - player_input["up"]
        screen.blit(blueb_utton,(0,60))
        screen.blit(b_utton,(998,650))
        
        for obj in objects:
            obj.update()
            
        for b in buttons1:
            if check_collisions(b, player) and b in objects:
                objects.remove(b)
                buttons1.remove(b)
                red_toggled = not red_toggled

        if not red_toggled:
            screen.blit(redcage, (990, 50))
            rect_r_cage = pg.Rect(990,50,60,60)
            if playerrect.colliderect(rect_r_cage):
                if playerrect.right >= 990 and playerrect.right <= 1000:
                    player.x = player.x -4
                if playerrect.top <= 110 and playerrect.top >= 105:
                    player.y = player.y + 4
            
        for b in buttons2:
            if check_collisions(b, player) and b in objects:
                objects.remove(b)
                buttons2.remove(b)
                blue_toggled = not blue_toggled

        if not blue_toggled:
            screen.blit(bluecage, (990, 640))
            rect_b_cage = pg.Rect(990,640,60,60)
            if playerrect.colliderect(rect_b_cage):
                if playerrect.right >= 990 and playerrect.right <= 1000:
                    player.x = player.x -4
                if playerrect.bottom >= 640 and playerrect.bottom <= 645:
                    player.y = player.y -4
           
        pg.display.update()
     
        # --- Limit to 60 frames per second
        clock.tick(60)

def death():
    global menuSelect
    objects.clear()
    dead = True

    while dead:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                quit()
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_b:
                    dead = False
                    menuSelect = 3
                if event.key == pg.K_q:
                    pg.quit()
                    quit()
            if event.type == pg.MOUSEBUTTONDOWN:
                if event.button == 1:
                    pos = pg.mouse.get_pos()
                    if event.button == 1:
                        pos = pg.mouse.get_pos()
                        if back_rect.collidepoint(pos):
                            dead = False
                            menuSelect = 3

        screen.fill(BLACK)
        back_rect = pg.draw.rect(screen, BLACK, [25,25,125,65])
        pg.draw.rect(screen, WHITE, [25,25,125,65],(5))
        text3 = menu_options_font.render("BACK", True, WHITE)
        death = level_font.render("You died...", True, WHITE)
        screen.blit(text3, [44,42])
        screen.blit(death, [220,285])
       
        pg.display.update()
     
        # --- Limit to 60 frames per second
        clock.tick(60)
def win():
    global menuSelect, total_time
    time = 100 - total_time 
    objects.clear()
    counter = 3
    pg.time.set_timer(pg.USEREVENT, 1000)
    score_reveal = False
    win = True

    while win:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                quit()
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_b:
                    win = False
                    menuSelect = 3
                if event.key == pg.K_q:
                    pg.quit()
                    quit()
            if event.type == pg.MOUSEBUTTONDOWN:
                if event.button == 1:
                    pos = pg.mouse.get_pos()
                    if event.button == 1:
                        pos = pg.mouse.get_pos()
                        if back_rect.collidepoint(pos):
                            win = False
                            menuSelect = 3
            if event.type == pg.USEREVENT: 
                counter -= 1
                if counter > 0:
                    pass
                else:
                    score_reveal = True
            
        screen.blit(background, (0,0))
        back_rect = pg.draw.rect(screen, BLACK, [25,25,125,65])
        pg.draw.rect(screen, WHITE, [25,25,125,65],(5))
        pg.draw.rect(screen, BLACK, [125,125,850,200])
        pg.draw.rect(screen, WHITE, [125,125,850,200],(5))
        pg.draw.rect(screen, BLACK, [85,385,440,300])
        pg.draw.rect(screen, WHITE, [85,385,440,300],(5))
        pg.draw.rect(screen, BLACK, [545,385,460,300])
        pg.draw.rect(screen, WHITE, [545,385,460,300],(5))
        text3 = menu_options_font.render("BACK", True, WHITE)
        reunited = info_font.render("The golden bandicoots are reunited...", True, WHITE)
        congrats = level_font.render("Well Done!", True, WHITE)
        final_score1 = title_font.render("Your final score:", True, WHITE)
        if score_reveal == True:
            final_score2 = score_font.render(f"{time},000!!!", True, WHITE)
        else:
            final_score2 = score_font.render("", True, WHITE)

        screen.blit(text3, [44,42])
        screen.blit(congrats, [200,165])
        screen.blit(final_score1, [100,435])
        screen.blit(final_score2, [95,515])
        screen.blit(reunited, [560, 400])
        screen.blit(family_gb, [595, 435])
        pg.display.update()
     
        # --- Limit to 60 frames per second
        clock.tick(60)
gameMenu()
while True:

    if menuSelect == 0:
        gameMenu()
    elif menuSelect == 1:
        information()
    elif menuSelect == 2:
        donate()
    elif menuSelect == 3:
        level_selection()
    elif menuSelect == 4:
        game_1()
    elif menuSelect == 5:
        game_2()
    elif menuSelect == 6:
        game_3()
    elif menuSelect == 7:
        death()
    elif menuSelect == 8:
        win()
    elif menuSelect == 9:
        pg.quit()
        quit()
