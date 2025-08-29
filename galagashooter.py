import pgzrun, pyautogui, random
WIDTH, HEIGHT = pyautogui.size()
score = 0
lives = 3
enemies = []
bullets = []
enemybullets = []
galaga = Actor("galaga", (WIDTH // 2, HEIGHT -100))
galaga.dead = False
galaga.cooldown = 90
direction = 3
gamestage = "start"
def draw():
    global gamestage
    screen.clear()
    if gamestage == "start":
        screen.draw.text("Galaga Shooter", center=(WIDTH // 2, HEIGHT // 2 - 100), color="yellow", fontsize=100)
        screen.draw.text("Click to start the game", center=(WIDTH // 2, HEIGHT // 2), color="white", fontsize=50)
    elif gamestage == "play":
        if not galaga.dead:
            galaga.draw()
        for i in enemies:
            i.draw()
        for i in bullets:
            i.draw()
        for i in enemybullets:
            i.draw()
    screen.draw.text(f"Score: {score}", (10, 10), color="white", fontsize=40)
    screen.draw.text(f"Lives: {lives}", (WIDTH - 150, 10), color="white", fontsize=40)
    if lives <= 0:
        gamestage = "Game Over"
        screen.clear()
        screen.draw.text("Game Over", center=(WIDTH // 2, HEIGHT // 2), color="red", fontsize=100)
        screen.draw.text(f"Final Score: {score}", center=(WIDTH // 2, HEIGHT // 2 + 100), color="white", fontsize=60)
        
    
def update():
    global direction, score, lives
    print(len(enemies))
    if gamestage == "play":
        #print(len(enemies))
        galaga.x += direction
        if galaga.x < 0 or galaga.x > WIDTH:
            direction *= -1
        for i in enemies:
            i.y += 5
            i.x += random.randint(-10,10)
            if i.y > HEIGHT:
                enemies.remove(i)
            for b in bullets:
                if i.colliderect(b):
                    enemies.remove(i)
                    bullets.remove(b)
                    score += 1
                for eb in enemybullets:
                    if eb.y > HEIGHT:
                        enemybullets.remove(eb)
                    if eb.colliderect(galaga) and not galaga.dead:
                        enemybullets.remove(eb)
                        lives -= 1
                        score -= 1
                        galaga.dead = True
                    if b.colliderect(eb):
                        if eb in enemybullets:
                            enemybullets.remove(eb)
                        if b in bullets:
                            bullets.remove(b)
                        score += 1
            if galaga.colliderect(i) and not galaga.dead:
                galaga.dead = True
                enemies.remove(i)
                lives-=1
            #print(lives)
            if galaga.dead:
                galaga.cooldown -= 1
                if galaga.cooldown <= 0:
                    galaga.dead = False
                    galaga.cooldown = 130
                    galaga.x, galaga.y = WIDTH // 2, HEIGHT - 100
                    if lives <= 0:
                        print("Game Over")
        for i in enemies:
            if random.randint(0, 100) < 3:
                enemybullet = Actor("bullet", (i.x, i.y + 30))
                enemybullets.append(enemybullet)
        print(len(enemybullets))
        for i in enemybullets:
            i.y += 10

                    
        for bullet in bullets:
            bullet.y -= 10
            if bullet.y < 0:
                bullets.remove(bullet)

def on_key_down(key):
    if key == keys.LEFT:
        galaga.x -= 10
    elif key == keys.RIGHT:
        galaga.x += 10


def on_mouse_down(pos):
    global direction, gamestage
    bullet = Actor("bullet", (galaga.x, galaga.y - 30))
    bullets.append(bullet)
    bullet.y += direction
    if gamestage == "start":
        gamestage = "play"
        return
    

def actors():
    if gamestage == "play":
        villain = Actor("bug", (random.randint(0, WIDTH), 0))
        enemies.append(villain)

def create_enemy_bullet():
    for i in enemies:
        enemybullet = Actor("bullet2", (i.x, i.y + 30))
        enemybullets.append(enemybullet)           
clock.schedule_interval(actors, 1.0)


pgzrun.go()