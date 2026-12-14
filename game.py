import math
import random
import sys

import pgzrun
from pygame import Rect

WIDTH = 800
HEIGHT = 480

game_state = "menu" 
music_on = True
menu_buttons = []
enemies = [] 
coins = []

music.play('musica')
music.set_volume(0.3)

coin_sound = tone.create('A3', 0.1)
hit_sound = tone.create('E2', 0.2)

hero = Actor('idle1')
hero.images_idle = ['idle1', 'idle2', 'idle3', 'idle4', 'idle5']
hero.images_run = ['run1', 'run2', 'run3', 'run4', 'run5', 'run6', 'run7', 'run8']
hero.animation_index = 0
hero.animation_speed = 0.1
hero.is_moving = False
hero.life = 2
hero.pos = (50, 50)

class Enemy:
    def __init__(self, x, y):
        self.actor = Actor('enemy_fly1', (x, y))
        self.images_flying = ['enemy_fly1', 'enemy_fly2', 'enemy_fly3', 'enemy_fly4']
        self.animation_index = 0
        self.animation_speed = 0.1
        self.speed_x = random.uniform(-3, 3)  
        self.speed_y = random.uniform(-3, 3)

    def update(self):
        self.animation_index += self.animation_speed
        if self.animation_index >= len(self.images_flying):
            self.animation_index = 0
        self.actor.image = self.images_flying[int(self.animation_index)]
            
        self.actor.x += self.speed_x
        self.actor.y += self.speed_y

        if random.random() < 0.02:
            self.speed_x = random.uniform(-3, 3)
            self.speed_y = random.uniform(-3, 3)

        if self.actor.left < 0 or self.actor.right > WIDTH:
            self.speed_x *= -1 
        if self.actor.top < 0 or self.actor.bottom > HEIGHT:
            self.speed_y *= -1

    def draw(self):
        self.actor.draw()

SAFE_DISTANCE = 150


def random_point_far_from_hero():
    while True:
        x = random.randint(50, WIDTH - 50)
        y = random.randint(50, HEIGHT - 50)
        if math.hypot(x - hero.x, y - hero.y) >= SAFE_DISTANCE:
            return x, y


def create_game_objects():
    global enemies, coins
    enemies = [Enemy(*random_point_far_from_hero()) for _ in range(10)]
    coins = [Actor('coin', (random.randint(100, WIDTH-100), random.randint(100, HEIGHT-100))) for _ in range(3)]

def create_menu_buttons():
    global menu_buttons
    button_width = 200
    button_height = 50
    start_y = 200
    spacing = 80
    menu_buttons = [
        {
            'rect': Rect((WIDTH//2 - button_width//2, start_y), (button_width, button_height)),
            'action': 'start'
        },
        {
            'rect': Rect((WIDTH//2 - button_width//2, start_y + spacing), (button_width, button_height)),
            'action': 'music'
        },
        {
            'rect': Rect((WIDTH//2 - button_width//2, start_y + spacing*2), (button_width, button_height)),
            'action': 'quit'
        }
    ]

def draw():
    screen.clear()
    if game_state == "menu":
        screen.draw.text("Colete as 3 moedas e chegue à área verde.", center=(WIDTH // 2, 90), fontsize=32, color="white")
        screen.draw.text("Desvie dos demônios que voam pelo céu. Setas para mover.", center=(WIDTH // 2, 130), fontsize=24, color="lightgray")
        for btn in menu_buttons:
            screen.draw.filled_rect(btn['rect'], color="white")
            text = "Música: ON" if btn['action'] == 'music' and music_on else "Música: OFF" if btn['action'] == 'music' else "Iniciar" if btn['action'] == 'start' else "Sair"
            screen.draw.text(text, center=(btn['rect'].x + btn['rect'].width//2, btn['rect'].y + btn['rect'].height//2), fontsize=30, color=(50, 50, 50))

    elif game_state == "playing":
        screen.fill((100, 150, 200))
        screen.draw.filled_rect(Rect((int(WIDTH*0.5), HEIGHT - 50), (int(WIDTH*0.5), 50)), "darkgreen")        
        hero.draw()
        for coin in coins:
            coin.draw()
        for enemy in enemies:
            enemy.draw()
        screen.draw.text(f'Vidas: {hero.life}   Moedas: {3 - len(coins)}/3', (10, 10), fontsize=30, color="white")
        screen.draw.text('Chegada', center=(int(WIDTH * 0.75), HEIGHT - 25), fontsize=26, color="white")
    elif game_state == "lose":
        screen.draw.text("Você perdeu!", center=(WIDTH // 2, HEIGHT // 2), fontsize=50, color="red")
        screen.draw.text("Pressione Space para voltar ao menu inicial",center=(WIDTH // 2, 50 + HEIGHT // 2), fontsize=25, color="red")
    elif game_state == "win":
        screen.draw.text("Você venceu!", center=(WIDTH // 2, HEIGHT // 2), fontsize=50, color="green")
        screen.draw.text("Pressione Space para voltar ao menu inicial",center=(WIDTH // 2, 50 + HEIGHT // 2), fontsize=25, color="green")

def on_mouse_down(pos):
    global game_state, music_on
    if game_state == "menu":
        for btn in menu_buttons:
            if btn['rect'].collidepoint(pos):
                if btn['action'] == 'start':
                    game_state = "playing"
                    hero.life = 2
                    hero.pos = (50, 50)
                    create_game_objects()
                elif btn['action'] == 'music':
                    music_on = not music_on
                    if music_on:
                        music.unpause()
                    else:
                        music.pause()
                elif btn['action'] == 'quit':
                    sys.exit()

def update():
    global hero
    global game_state
    hero.is_moving = False
    if game_state != "playing":
        return
    if keyboard.up:
        hero.y = max(25, hero.y - 5)
        hero.is_moving = True
    if keyboard.down:
        hero.y = min(HEIGHT - 25, hero.y + 5)
        hero.is_moving = True
    if keyboard.left:
        hero.x = max(25, hero.x - 5)
        hero.is_moving = True
    if keyboard.right:
        hero.x = min(WIDTH - 25, hero.x + 5)
        hero.is_moving = True
    update_animation()
    check_collisions()
    for enemy in enemies:
        enemy.update() 
    if hero.life <= 0:
        game_state = "lose"
        return
        
    for coin in coins[:]:
        if hero.colliderect(coin):
            if music_on:
                coin_sound.play()
            coins.remove(coin)
    
    if hero.y >= HEIGHT-50 and hero.x >= WIDTH*0.5 and len(coins) == 0:
        game_state = "win" 
        return

def update_animation():
    hero.animation_index += hero.animation_speed
    if hero.animation_index >= len(hero.images_run):
        hero.animation_index = 0
    if hero.is_moving:
        hero.image = hero.images_run[int(hero.animation_index)]
    else:
        hero.image = hero.images_idle[int(hero.animation_index) % len(hero.images_idle)]
def on_key_down(key):
    global game_state, hero
    if key == keys.SPACE:
        if game_state in ("lose", "win"):
            game_state = "menu"
            hero.life = 2
            hero.pos = (50, 50)
            
def check_collisions():
    global enemies, hero
    collision_radius = 35 
            
    for enemy in enemies[:]:
        dx = hero.x - enemy.actor.x
        dy = hero.y - enemy.actor.y
        distance = math.hypot(dx, dy)
        
        if distance < collision_radius:
            hero.life -= 1
            enemies.remove(enemy)
            if music_on:
                hit_sound.play()

create_menu_buttons()
pgzrun.go()
