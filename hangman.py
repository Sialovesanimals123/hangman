# to import libraries run commands on terminal 
    # python3 -m pip install pygame-ce pygwidgets

import pygame
import pygwidgets
import random
import string
import sys 


# -----------------------------
# Colors
# -----------------------------
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (80, 150, 255)
RED = (220, 60, 60)
GREEN = (40, 170, 80)


# -----------------------------
# Basic setup
# -----------------------------
pygame.init()

WIDTH = 1000
HEIGHT = 900
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Hangman")
clock = pygame.time.Clock()


# -----------------------------
# Word list
# -----------------------------
words = [
    "PYTHON", "SCHOOL", "COMPUTER", "HANGMAN", "KEYBOARD", "PYGAME", "STUDENT", "MONKEY", "PLANET", "FLOWER",
    "APPLE", "BEACH", "BLIND", "BRAVE", "BRICK", "CHAIR", "CLOCK", "CLOUD", "TRUCK", "WATER",
    "CROWN", "DANCE", "DIRTY", "DRINK", "EARTH", "FLAME", "FLUTE", "FRUIT", 
    "GHOST", "GRAPE", "GREEN", "HOUSE", "JUICE", "LIGHT", "LUNCH", "MONEY", 
    "MOUSE", "PLANT", "RADIO", "SHARK", "SMILE", "SNAKE", "SPOON", "TRAIN", "YELLOW",
    "ANIMAL", "ASTRON", "BANANA", "BASKET", "BOTTLE", "BRIDGE", "CAMERA", "CASTLE", 
    "CHURCH", "CIRCLE", "DOCTOR", "DRAGON", "FAMILY", "FARMER", "FLOWER", "FOREST", 
    "GUITAR", "JACKET", "JUNGLE", "KITTEN", "MONKEY", "ORANGE", "PENCIL", "PLANET", 
    "POCKET", "RABBIT", "ROCKET", "SHADOW", "SILVER", "SQUARE", "TOMATO", "WIZARD", 
    "BALLOON", "BICYCLE", "BLANKET", "CHICKEN", "COLLEGE", "COOKING", "COUNTRY", "DIAMOND", 
    "FESTIVAL", "FORWARD", "GAMBLER", "GARDEN", "HOLIDAY", "JOURNEY", "KITCHEN", "LANTERN", 
    "MONSTER", "MORNING", "OCTOPUS", "PENGUIN", "PERFUME", "PLASTIC", "PRINTER", "PUPPET", 
    "PURPLE", "SNAKEWAY", "SOLDIER", "SPIDER", "STATION", "SURFACE", "TURTLE", "WEATHER", 
    "WHISPER","MARKET", "WINTER", "BASEBALL", "AIRPLANE", "ELEPHANT", "NOTEBOOK", "PAINTING",
    "TREASURE", "SUNSHINE", "MOUNTAIN", "LANGUAGE", "HOSPITAL", "BUILDING", "BASEMENT", "FOOTBALL", 
    "BACKPACK", "RAINDROP","SEASHORE", "CHOCOLATE", "UMBRELLA"
]


# -----------------------------
# Load hangman images 
# -----------------------------
img0 = pygwidgets.Image(window,(90,220),"0.png")
img0.scale(400,400)

img1 = pygwidgets.Image(window,(90,220),"1.png")
img1.scale(400,400)

img2 = pygwidgets.Image(window,(90,220),"2.png")
img2.scale(400,400)

img3 = pygwidgets.Image(window,(90,220),"3.png")
img3.scale(400,400)

img4 = pygwidgets.Image(window,(90,220),"4.png")
img4.scale(400,400)

img5 = pygwidgets.Image(window,(90,220),"5.png")
img5.scale(400,400)

img6 = pygwidgets.Image(window,(90,220),"6.png")
img6.scale(400,400)

img7 = pygwidgets.Image(window,(90,220),"7.png")
img7.scale(400,400)

img8 = pygwidgets.Image(window,(90,220),"8.png")
img8.scale(400,400)

wow = pygwidgets.TextButton(window,(850,50),"Play Again")
wow.hide()

next = pygwidgets.TextButton(window,(850,50),"Next Word")
next.hide()
streak = 0




# finish adding all images and scale

hangman_images = [
    img0,
    img1,
    img2,
    img3,
    img4,
    img5,
    img6,
    img7,
    img8,

]

# Fonts
fonts = pygame.font.SysFont("Arial",40)
small_font = pygame.font.SysFont("Arial",25)
Big_font = pygame.font.SysFont("Arial",70)

# Game Variables


word = random.choice(words)
img_count = 1
guessed_letters = []
wrong_guesses = 0
max_wrong_guesses = 8
word_guessed = False
game_over = False

# check if letter is in guessed words, if not, show it as _
def get_hidden_words():
    hidden_word = ""
    for letter in word:   #apple  - _ _ _ _ _
        if letter in guessed_letters:
            hidden_word = hidden_word + letter + " "
        else:
            hidden_word += "_ "
    return hidden_word



def check_word_guessed():
    for letter in word:
        if letter not in guessed_letters :
            return False
       
    return True
        

while True:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            break
        # APPLE -> _ _ _ _ _
        if event.type == pygame.KEYDOWN: #if any keydown happened -> eg. a
            letter = event.unicode.upper() #letter = A
            
            if letter not in guessed_letters: #A is not in guessed_letters
                guessed_letters.append(letter)  #guessed_letters = [ "A"]

                if letter not in word:
                    wrong_guesses = wrong_guesses + 1
                    if max_wrong_guesses == wrong_guesses: 
                        game_over = True
                        ("game over happened here")

                if check_word_guessed():
                    word_guessed = True
                    streak += 1
                    next.show()

        if wow.handleEvent(event):
            word = random.choice(words)
            guessed_letters = []
            wrong_guesses = 0
            word_guessed = False
            game_over = False
            wow.hide()
            
        if next.handleEvent(event):
            word = random.choice(words)
            guessed_letters = []
            wrong_guesses = 0
            word_guessed = False
            game_over = False
            next.hide()

    
    # -----------------------------
    # Draw background
    # -----------------------------
    window.fill(WHITE)

    if game_over == True:
        streak = 0
        wow.show()
        game_over_text = Big_font.render("GAME OVER",True,RED)
        window.blit(game_over_text,(250,500))
        correct_word_text = fonts.render(f"The correct word was : {word}",True,GREEN)
        window.blit(correct_word_text,(250,600))
        
    # Draw elements and texts
    if wrong_guesses >= 8:
        wrong_guesses = 8

    hangman_images[wrong_guesses].draw()

    hidden_word = get_hidden_words()
    display_word =Big_font.render(hidden_word,True,BLACK)
    window.blit(display_word,(450,180))

    streak_text = fonts.render(f"Streak:{streak}",True, RED)
    window.blit(streak_text,(10,10))

    if word_guessed == True:
        win_text = fonts.render("Wohhoo!! Correct!", True, GREEN)
        window.blit(win_text,(300,10))
    

    wow.draw()
    next.draw()
    
    pygame.display.update()
    clock.tick(30)
   
# Homework:
# if game_over true then show Game Over text and also a text which shows what was the correct word.
