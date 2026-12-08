#import the pygame library 
import pygame 
import random
import datetime
import time
import os
import requests
username=input("Enter a username to be written to the leaderboard automatically: ")
enableHardMode=input("Enable Hard Mode? (YES/NO) ")
enableDebug=input("Enable Debug Mode? (YES/NO) [Gives you information on update failures and other information]")
if enableDebug.upper() == "YES":
  enableDebug = True
elif enableDebug.upper() == "NO":
  enableDebug = False
else:
  enableDebug = False
if enableHardMode.upper() == "YES":
  enableHardMode = True
elif enableHardMode.upper() == "NO":
  enableHardMode = False
else:
  enableHardMode = False
  if enableDebug == True:
    print("Response given is invalid, Defaulting HM to OFF")
os.environ['SDL_VIDEO_WINDOW_POS'] = "%d,%d" % (0,0)
bullets=[]
bullet_rects=[]
enemy_list=[]
enemy_rects=[]
enemy_health=[]
bg_island_list=["BGVanilla.png","BGReef.png","BGWilds.png","BGCorruption.png"]
val_hurt_ran=["impact_val1.ogg","impact_val2.ogg","impact_val3.ogg"]
aethermusic_ran=["Aether1.mp3","Aether2.mp3","Aether3.mp3"]
bullet_fails=0
enemy_fails=0
mine_fails=0
wasSent=False
#start the pygame module 
pygame.mixer.init()
pygame.init() 
#variables for screen size: 
screen_width=700
screen_height=1000
hasSpawned=False
hasSpawnedFinal=False
finalDead = False
if enableHardMode == True:
  threshold=70
else:
  threshold=85
inAether=False
#color code constants 
THE_END = (33, 24, 36)
THE_AETHER = (24,155,204)
RED=(200,0,0)
GRN=(0,200,0)
BLU=(0,0,200)
#other variable initializers (fonts, text, images, etc)
bullet='bullet_up.png'
goldenbullet='bullet_golden.png'
mine='cosmic_mine.png'
player='player.png'
enemy='enemy.png'
enemyOLantern='enemy_hwn.png'
santaenemy='enemy_xmas.png'
dokenemy='enemy_dk.png'
ninemy='enemy_msp.png'
americanenemy='enemy_j4.png'
hmenemy='enemy_hm.png'
enemy_img_list=[enemy, enemyOLantern, santaenemy, ninemy, americanenemy, dokenemy, hmenemy]
boss='boss.png'
final_boss='final_boss.png'
queen_boss='queen_boss.png'
screen_go='GameOver.png'
x=325
aethercontrol=False
scroll_y=-1024
firedMine=False
mine_cooldown=500
playerbase=850
frame_ticks=0
canFireMine=False
enemy_limit=25
mx=x
if enableHardMode == False:
  try:
    eternalholiday=int(input("Set the theme for your run (96-100 for Halloween, 91-95 for Christmas, 86-90 for MS+ Release, 81-85 for Independence Day, 76-80 for DDLC Release) "))
  except ValueError:
    if enableDebug == True:
      print("Invalid input, setting to default (0)")
    eternalholiday=0
else:
  eternalholiday=0
bossSprite=pygame.image.load(boss)
finalbossSprite=pygame.image.load(final_boss)
queenbossSprite=pygame.image.load(queen_boss)
bossRect=bossSprite.get_rect()
finalbossRect=finalbossSprite.get_rect()
queenbossRect=queenbossSprite.get_rect()
boss_y=-200
finalboss_y=-400
queenboss_y=-200
spawnedBoss=False
spawnedFinalBoss=False
spawnedQueenBoss=False
hasSpawnedQueen=False
boss_health_base=1500
finalboss_health_base=6000
queenboss_health_base=7000
queenboss_health=queenboss_health_base
finalboss_health=finalboss_health_base
boss_health=boss_health_base
boss_deaths=0
enemies_killed=0
enemies_escaped=0
state="Loop"
played=False
enemySpawnChance=0
my=playerbase
score=0
highscore=score
if (eternalholiday > 95 and eternalholiday <= 100):
  bg_island_choice="BGHalloween.png"
elif (eternalholiday > 90 and eternalholiday <= 95):
  bg_island_choice="BGChristmas.png"
elif (eternalholiday > 85 and eternalholiday <= 90):
  bg_island_choice="BGMinesweeper.png"
elif (eternalholiday > 80 and eternalholiday <= 85):
  bg_island_choice="BGAmericanVanilla.png"
elif (eternalholiday > 75 and eternalholiday <= 80):
    bg_island_choice="BGDDLC.png"
elif enableHardMode == True:
  bg_island_choice="BGHardMode.png"
else:
  bg_island_choice=bg_island_list[random.randint(0,3)]
bg_islands=bg_island_choice
def draw_player(sprite, posx, posy):
  screen.blit(sprite, (posx, posy))
def update_bullet(rate):
  global score
  global enemies_killed
  global spawnedBoss
  global boss_health
  global boss_deaths
  global spawnedFinalBoss
  global finalboss_health
  global spawnedQueenBoss
  global queenboss_health
  global finalDead
  global bullet_fails
  for i in range(0,len(bullets)-1):
    try:
      bullet_rects[i].y-=rate
      if bullet_rects[i].y <= -50:
        bullets.remove(bullets[i])
        bullet_rects.remove(bullet_rects[i])
      elif bullet_rects[i].colliderect(bossRect) and spawnedBoss==True:
        if boss_health<=0:
          spawnedBoss=False
          boss_deaths+=1
          score+=2000
          kill.play()
          boom.play()
          bullets.remove(bullets[i])
          bullet_rects.remove(bullet_rects[i])
        else:
          boss_health-=10
          impact.play()
          bullets.remove(bullets[i])
          bullet_rects.remove(bullet_rects[i])
      elif bullet_rects[i].colliderect(finalbossRect) and spawnedFinalBoss==True:
        if finalboss_health<=0:
          spawnedFinalBoss=False
          score+=10000
          kill.play()
          boom.play()
          bullets.remove(bullets[i])
          bullet_rects.remove(bullet_rects[i])
          finalDead=True
        else:
          finalboss_health-=5
          impact.play()
          bullets.remove(bullets[i])
          bullet_rects.remove(bullet_rects[i])
      elif bullet_rects[i].colliderect(queenbossRect) and spawnedQueenBoss==True:
        if queenboss_health<=0:
          spawnedQueenBoss=False
          score+=25000
          kill_valkyrie.play()
          boom.play()
          bullets.remove(bullets[i])
          bullet_rects.remove(bullet_rects[i])
        else:
          queenboss_health-=5
          valkyrie_hurt.play()
          bullets.remove(bullets[i])
          bullet_rects.remove(bullet_rects[i])
      for h in range(0, len(enemy_list)-1):
          if bullet_rects[i].colliderect(enemy_rects[h]):
            if enemy_health[h] <= 0:
              enemy_list.remove(enemy_list[h])
              enemy_rects.remove(enemy_rects[h])
              enemy_health.remove(enemy_health[h])
              if inAether == True:
                score+=200
              else:
                score+=100
              if inAether == True:
                kill_valkyrie.play()
              else:
                kill.play()
              enemies_killed+=1
            else:
              if enableHardMode == True:
                enemy_health[h]-=20
              else:
                enemy_health[h]-=25
              bullets.remove(bullets[i])
              bullet_rects.remove(bullet_rects[i])
              if inAether == True:
                valkyrie_hurt.play()
              else:
                impact.play()
    except:
      bullet_fails+=1
      if enableDebug == True:
        print("A bullet attempted to update when it does not exist. (Instance #"+str(bullet_fails)+")")
played2=False
def create_bullet():
  global playerbulletRect
  if inAether == True:
      playerbulletSprite = pygame.image.load(goldenbullet)
  else:
    playerbulletSprite = pygame.image.load(bullet)
  bullets.append(playerbulletSprite)
  playerbulletRect = playerbulletSprite.get_rect()
  playerbulletRect.x=x
  playerbulletRect.y=850
  bullet_rects.append(playerbulletRect)  
def update_enemy(rate):
  global enemies_escaped
  global enemy_fails
  try:
    for h in range(0,len(enemy_list)-1):
      enemy_rects[h].y+=rate
      if enemy_rects[h].y >= 1064:
        enemy_list.remove(enemy_list[h])
        enemy_rects.remove(enemy_rects[h])
        enemy_health.remove(enemy_health[h])
        enemies_escaped+=1
        alarm.play()
  except:
    enemy_fails+=1
    if enableDebug == True:
      print("An enemy has tried to update while it's already dead. (Instance #"+str(enemy_fails)+")")
def spawn_enemy(posx,posy,hp):
  global enemyRect
  if inAether==True:
    if enableHardMode == True:
      enemySprite=pygame.image.load("enemy_aether_hm.png")
    else:
      enemySprite=pygame.image.load("enemy_aether.png")
  else:
    if (eternalholiday > 95 and eternalholiday <= 100):
      enemySprite=pygame.image.load(enemy_img_list[1])
    elif (eternalholiday > 90 and eternalholiday <= 95):
      enemySprite=pygame.image.load(enemy_img_list[2])
    elif (eternalholiday > 85 and eternalholiday <= 90):
      enemySprite=pygame.image.load(enemy_img_list[3])
    elif (eternalholiday > 80 and eternalholiday <= 85):
      enemySprite=pygame.image.load(enemy_img_list[4])
    elif (eternalholiday > 75 and eternalholiday <= 80):
      enemySprite=pygame.image.load(enemy_img_list[5])
    elif enableHardMode == True:
      enemySprite=pygame.image.load(enemy_img_list[6])
    else:
      enemySprite=pygame.image.load(enemy_img_list[0])
  enemy_list.append(enemySprite)
  enemyRect=enemySprite.get_rect()
  enemyRect.y=posy
  enemyRect.x=posx
  enemy_rects.append(enemyRect)
  enemy_health.append(hp)
def move_player(dir, modifier):
  global x
  if dir == 0:
    x-=modifier
  elif dir == 1:
    x+=modifier
cosmic_mine_sound = pygame.mixer.Sound("cosmic_mine_fire.mp3")
boom = pygame.mixer.Sound("boom.ogg")
cosmic_mine_recharge= pygame.mixer.Sound("cosmic_mine_recharge.mp3")
kill=pygame.mixer.Sound("enemy_dead.mp3")
if random.randint(0,100) >= 75:
  impact=pygame.mixer.Sound("impact_fatmagic.mp3")
else:
  impact=pygame.mixer.Sound("impact.mp3")
valkyrie_hurt=pygame.mixer.Sound(val_hurt_ran[random.randint(0,2)])
kill_valkyrie=pygame.mixer.Sound("val_death.ogg")
begin=pygame.mixer.Sound("start.mp3")
bulletenemysounds=pygame.mixer.Channel(1)
minesounds=pygame.mixer.Channel(2)
alarm=pygame.mixer.Sound("escape_warning.wav")
screenSprite=pygame.image.load(screen_go)
try:
  if (eternalholiday > 95 and eternalholiday <= 100):
    background = "EndHwn.mp3"
  elif (eternalholiday > 90 and eternalholiday <= 95):
    background = "EndXmas.mp3"
  elif (eternalholiday > 85 and eternalholiday <= 90):
    background = "EndMS.mp3"
  elif (eternalholiday > 75 and eternalholiday <= 80):
    background = "EndLC.mp3"
  elif enableHardMode == True:
    background = "EndHM.mp3"
  else:
    background = "End.mp3"
  background_aether = aethermusic_ran[random.randint(0,2)]
  
  currentMusic=pygame.mixer.music.load(background)
  pygame.mixer.music.play(loops=-1, start=0.0, fade_ms=0)  
except:
  if enableDebug == True:
    print("Missing the file for music!")
if enableHardMode == True:
  time.sleep(6)
#create a screen with dimensions 
screen = pygame.display.set_mode((screen_width, screen_height))
font = pygame.font.SysFont("arial", 72)
#set the screen caption 
if enableHardMode == True:
  pygame.display.set_caption("The End: The Space Shooter (Hard Mode)") 
else:
  pygame.display.set_caption("The End: The Space Shooter") 
screen.fill(THE_END)
#the clock will be used to regulate the frame rate 
clock = pygame.time.Clock() 
#variable to control the game loop 
keep_playing=True 
#Game Loop - needed to keep updating and redrawing the screen 
print("\033[H\033[J", end="")
bulletenemysounds.play(begin,loops=0,maxtime=0,fade_ms=0)
while keep_playing==True: 
  #iterates over the current list of events(checks for events)  
  for event in pygame.event.get(): 
    #will stop the game loop if escape is pressed 
    if event.type == pygame.QUIT:
      keep_playing = False
  valkyrie_hurt=pygame.mixer.Sound(val_hurt_ran[random.randint(0,2)])
  text = font.render(str(round(score)), True, GRN)
  texthigh = font.render(str(round(highscore)), True, GRN)
  text2=font.render(str(enemies_killed), True, GRN)
  text3=font.render(str(boss_health), True, BLU)
  text4=font.render(str(enemies_escaped), True, RED)
  text5=font.render(str(finalboss_health), True, BLU)
  text6=font.render(str(queenboss_health), True, BLU)
  playerbulletSprite = pygame.image.load(bullet)
  background=pygame.image.load(bg_islands)
  mineSprite = pygame.image.load(mine)
  playerSprite = pygame.image.load(player)
  pressed = pygame.key.get_pressed()
  if (pressed[pygame.K_LEFT] or pressed[pygame.K_a]) and state=="Loop":
    move_player(0,7)
  elif (pressed[pygame.K_RIGHT] or pressed[pygame.K_d]) and state=="Loop":
    move_player(1,7)
  score+=0.1
  if pressed[pygame.K_m] and canFireMine == True and state=="Loop":
    if played2==False:
      played2=True
      minesounds.play(cosmic_mine_sound)
    canFireMine=False
    firedMine=True
    played=False
  if canFireMine==False and firedMine==True and state=="Loop":
    mx=mx
    my-=10
  else:
    mx=x
    my=playerbase
  if (pressed[pygame.K_f] or pressed[pygame.K_SPACE]) and state=="Loop":
    if frame_ticks == 15 or frame_ticks ==30 and state=="Loop":
      create_bullet()
  if spawnedFinalBoss==True:
    update_bullet(10)
  elif spawnedQueenBoss==True:
    update_bullet(15)
  else:
    update_bullet(5)
  if my <= 200 and state=="Loop":
    try:
      if spawnedBoss == True:
        boss_health-=475
      if spawnedFinalBoss == True:
        finalboss_health-=695
      if spawnedQueenBoss == True:
        queenboss_health-=865
      enemies_killed+=len(enemy_list)
      score+=len(enemy_list)*200
      enemy_list.clear()
      enemy_rects.clear()
      enemy_health.clear()
    except:
      mine_fails+=1
      if enableDebug == True:
        print("Cosmic Mine attempted to kill enemy that does not exist. (Instance #"+str(mine_fails)+")")
    minesounds.play(boom)
    played2=False
    mine_cooldown=1250
    my=playerbase
    firedMine=False
  if mine_cooldown <= 0 and state=="Loop":
    canFireMine=True
    if played==False and firedMine==False and state=="Loop":
      played=True
      minesounds.play(cosmic_mine_recharge)
    mine_cooldown=0
  else:
    mine_cooldown-=1
  if x >= 645 and state=="Loop":
    x=645
  if x <= -5 and state=="Loop":
    x=-5
  if len(enemy_list) <= enemy_limit and frame_ticks == 15 and enemySpawnChance > threshold and spawnedBoss==False and state=="Loop" and spawnedFinalBoss==False and spawnedQueenBoss == False:
    spawn_enemy(random.randint(0,screen_width-64), -50, 200)
  #all items drawn to the screen go here
  if inAether == True:
    screen.fill(THE_AETHER)
    if enableHardMode == True:
      hmenemy='enemy_aether_hm.png'
    else:
      enemy='enemy_aether.png'
    bg_island_choice="BGAether.png"
    bg_islands=bg_island_choice
  else:
    screen.fill(THE_END)
  screen.blit(background, (-256, scroll_y))
  screen.blit(mineSprite, (mx, my))
  if (enemies_killed >= 100 and enemies_killed <=115 and boss_deaths==0) or (enemies_killed >= 200 and enemies_killed <= 215 and boss_deaths==1) and spawnedBoss==False and hasSpawned==False and state=="Loop":
    spawnedBoss=True
    hasSpawned=True
  elif enemies_killed >= 300 and spawnedFinalBoss==False and hasSpawnedFinal==False and finalDead==False and state=="Loop" and boss_deaths>=2:
    spawnedFinalBoss=True
    hasSpawnedFinal=True
    finalDead=True
  elif enemies_killed >= 500 and inAether == False:
    inAether=True
    hasSpawnedFinal=False
    enemy_list.clear()
    enemy_health.clear()
    enemy_rects.clear()
  elif enemies_killed >= 700  and enemies_killed <= 715 and spawnedQueenBoss == False and hasSpawnedQueen==False and state=="Loop":
    spawnedQueenBoss=True
    hasSpawnedQueen=True
  elif (enemies_killed >= 1000 and enemies_killed <=1015) or (enemies_killed >= 1500 and enemies_killed <=1515) or (enemies_killed >= 2000 and enemies_killed <=2015) and hasSpawnedQueen == True and state == "Loop":
    for i in range(0,50):
      if len(enemy_list) <= 150:
        spawn_enemy(random.randint(0,screen_width-64),random.randint(-250,-75), 25)
  elif enemies_killed >=400 and enemies_killed <=415 and state == "Loop" and hasSpawnedQueen==True:
    for i in range(0,50):
      if len(enemy_list) <= 50:
        spawn_enemy(random.randint(0,screen_width-64),random.randint(-250,-75), 25)
  if spawnedBoss==True and state=="Loop":
    screen.blit(bossSprite, (234,boss_y))
    boss_y+=0.3
    bossRect.y=boss_y
    bossRect.x=234
    if boss_y>=1000:
      enemies_escaped=10
    if boss_health <= 1500 and boss_health >=1000 and state=="Loop":
      screen.blit(text3, (475, 825))
    elif boss_health <= 999 and boss_health >= 100 and state=="Loop":
      screen.blit(text3, (510, 825))
    elif boss_health <=99 and boss_health >=0 and state=="Loop":
      screen.blit(text3, (545, 825))
  if spawnedQueenBoss==True and state=="Loop":
    screen.blit(queenbossSprite, (234,queenboss_y))
    queenboss_y+=0.2
    queenbossRect.y=queenboss_y
    queenbossRect.x=234
    if queenboss_y>=1000:
      enemies_escaped=10
    if queenboss_health <= 7000 and queenboss_health >=1000 and state=="Loop":
      screen.blit(text6, (475, 825))
    elif queenboss_health <= 999 and queenboss_health >= 100 and state=="Loop":
      screen.blit(text6, (510, 825))
    elif queenboss_health <=99 and queenboss_health >=0 and state=="Loop":
      screen.blit(text6, (545, 825))
  if spawnedFinalBoss==True and state=="Loop":
    screen.blit(finalbossSprite, (158,finalboss_y))
    finalboss_y+=0.1
    finalbossRect.y=finalboss_y
    finalbossRect.x=158
    if finalboss_y >=1000:
      enemies_escaped=10
    if finalboss_health <= 6000 and finalboss_health >=1000 and state=="Loop":
      screen.blit(text5, (475, 825))
    elif finalboss_health <= 999 and finalboss_health >= 100 and state=="Loop":
      screen.blit(text5, (510, 825))
    elif finalboss_health <=99 and finalboss_health >=0 and state=="Loop":
      screen.blit(text5, (545, 825))
  if spawnedBoss==False and boss_deaths==1 and state=="Loop":
    if enableHardMode == True:
      threshold=60
    else:
      threshold=75
    hasSpawned=False
    boss_y=-100
    boss_health=boss_health_base
  elif spawnedBoss==False and hasSpawned==True and boss_deaths==2 and state=="Loop":
    if enableHardMode == True:
      threshold=55
    else:
      threshold=70
    enemy_limit=35
  elif spawnedFinalBoss==False and hasSpawned==True and hasSpawnedFinal==True and state=="Loop":
    if enableHardMode == True:
      threshold=20
    else:
      threshold=35
    enemy_limit=50
  elif inAether==True and state=="Loop" and hasSpawnedFinal==True and hasSpawned==True and spawnedFinalBoss==False:
    if enableHardMode == True:
      threshold=70
    else:
      threshold=85
    enemy_limit=75
  for bullet_number in range(0,len(bullets)-1):
    screen.blit(bullets[bullet_number], (bullet_rects[bullet_number].x,bullet_rects[bullet_number].y))
  for enemy_c in range(0,len(enemy_list)-1):
    screen.blit(enemy_list[enemy_c], (enemy_rects[enemy_c].x,enemy_rects[enemy_c].y))
  draw_player(playerSprite, x, playerbase)
  if scroll_y >= 1024:
    scroll_y=-1024
    if (eternalholiday > 95 and eternalholiday <= 100):
      bg_island_choice="BGHalloween.png"
    elif (eternalholiday > 90 and eternalholiday <= 95):
      bg_island_choice="BGChristmas.png"
    elif (eternalholiday > 85 and eternalholiday <= 90):
      bg_island_choice="BGMinesweeper.png"
    elif (eternalholiday > 80 and eternalholiday <= 85):
      bg_island_choice="BGAmericanVanilla.png"
    elif (eternalholiday > 75 and eternalholiday <= 80):
      bg_island_choice="BGDDLC.png"
    elif enableHardMode == True:
      bg_island_choice="BGHardMode.png"
    else:
      bg_island_choice=bg_island_list[random.randint(0,3)]
    bg_islands=bg_island_choice
  else:
    scroll_y+=2
  if enemies_escaped >=10 or (enemies_escaped > 0 and enableHardMode == True):
    state="Game Over"
    score=0
    screen.blit(screenSprite, (100,200))
    if wasSent==False:
      try:
        url = "http://127.0.0.1:3000/submit"
        parameters = {    "username": username,    "score": highscore}
        response = requests.get(url, params=parameters)
        response.raise_for_status()
        data = response.json()
        if enableDebug == True:
          print("Successfully written results to leaderboard:", data["result"])
      except:
        if enableDebug == True:
          print("The web server is not running, or the route given was invalid. Run the server in another terminal window or use a different method of running the server, or fix the route and try again.")
      wasSent=True
    if pressed[pygame.K_r]:
      state="Loop"
      wasSent=False
      enemies_escaped=0
      enemies_killed=0
      boss_y=-100
      boss_health=boss_health_base
      boss_deaths=0
      hasSpawned=False
      hasSpawnedFinal=False
      hasSpawnedQueen=False
      finalDead=False
      if enableHardMode == True:
        threshold=70
      else:
        threshold=85
      spawnedBoss=False
      enemy_limit=25
      bullets.clear()
      bullet_rects.clear()
      enemy_list.clear()
      enemy_rects.clear()
      enemy_health.clear()
      begin.play()
      inAether=False
      if aethercontrol == True and enableHardMode == False:
          aethercontrol=False
          try:
            currentMusic=pygame.mixer.music.load(background)
            pygame.mixer.music.play(loops=-1, start=0.0, fade_ms=0) 
          except:
            if enableDebug == True:
              print("Missing the file for music!")
  elif score >= highscore:
    highscore=score
  screen.blit(text,(0, 900))
  screen.blit(texthigh,(0, 0))
  screen.blit(text2,(0, 825))
  screen.blit(text4, (600, 900))
  if inAether==True and aethercontrol == False and enableHardMode == False:
    aethercontrol=True
    try:
      currentMusic=pygame.mixer.music.load(background_aether)
      pygame.mixer.music.play(loops=-1, start=0.0, fade_ms=0) 
    except:
      if enableDebug == True:
        print("Missing the file for music!")
  #This function call updates the screen 
  pygame.display.update() 
  update_enemy(1)
  #sets the frame rate
  clock.tick(60) 
  if frame_ticks >= 30:
    frame_ticks = 0
    enemySpawnChance=random.randint(0,100)
  else:
    if (hasSpawnedFinal==True and finalDead==True) or (inAether == True and hasSpawnedQueen == True):
      frame_ticks+=3
    else:
      frame_ticks+=1
#quits the pygame module 
pygame.quit() 
quit()
print("\033[H\033[J", end="")