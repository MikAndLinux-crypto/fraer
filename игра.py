#импорты
import pygame
import time
import random

#иниц. pygame
pygame.init()

экран = pygame.display.set_mode((1050, 540))

#переменные
mikk = pygame.time.Clock()
mike = 0
mik = True
mikii = False
rass_x = random.randint(50, 859)
rass_y = random.randint(50, 500)
bly = random.randint(100, 400)
x = 10
БЛ_К = (bly, x)
a = 600
b = 150
z = 0
Ч = (250, 250, 250)
Ж = 3
yx = random.randint(100, 400)
y = 1000 
rrr = True
fff = 0
iii3 = True


#
albus_timer = pygame.USEREVENT + 1
pygame.time.set_timer(albus_timer, 30000)

#
шрифт = pygame.font.Font('шрифт.ttf', 30)
текст = шрифт.render('очков ' + str(z), False, Ч)
текст2 = шрифт.render('жизней ' + str(Ж), False, Ч)

#подгружаем картинки и музыку
поле = pygame.image.load('фото/поле.png').convert_alpha()
звук = pygame.mixer.music.load('звуки/марио.mp3')
iii = pygame.mixer.Sound('звуки/game_over.wav')
iii2 = pygame.mixer.Sound('звуки/iii2.wav')
albuswav = pygame.mixer.Sound('звуки/albus.wav')
П_Вперед = [
    pygame.image.load('фото/персонаж/перед/перед1.png').convert_alpha(),
    pygame.image.load('фото/персонаж/перед/перед2.png').convert_alpha(),
    pygame.image.load('фото/персонаж/перед/перед3.png').convert_alpha(),
    pygame.image.load('фото/персонаж/перед/перед4.png').convert_alpha()
]
П_Зад = [
    pygame.image.load('фото/персонаж/зад/зад1.png').convert_alpha(),
    pygame.image.load('фото/персонаж/зад/зад2.png').convert_alpha(),
    pygame.image.load('фото/персонаж/зад/зад3.png').convert_alpha(),
    pygame.image.load('фото/персонаж/зад/зад4.png').convert_alpha()
]
П_Право = [
    pygame.image.load('фото/персонаж/право/право1.png').convert_alpha(),
    pygame.image.load('фото/персонаж/право/право2.png').convert_alpha(),
    pygame.image.load('фото/персонаж/право/право3.png').convert_alpha(),
    pygame.image.load('фото/персонаж/право/право4.png').convert_alpha()
]
П_Лево = [
    pygame.image.load('фото/персонаж/лево/лево1.png').convert_alpha(),
    pygame.image.load('фото/персонаж/лево/лево2.png').convert_alpha(),
    pygame.image.load('фото/персонаж/лево/лево3.png').convert_alpha(),
    pygame.image.load('фото/персонаж/лево/лево4.png').convert_alpha()
]
rass = pygame.image.load('фото/379.png').convert_alpha()
pole = pygame.image.load('фото/pole.png').convert_alpha()
pole2 = pygame.image.load('фото/pole2.jpg').convert_alpha()
pole3 = pygame.image.load('фото/pole3.jpg').convert_alpha()
pobeda = pygame.image.load('фото/pobeda.png').convert_alpha()
БЛ = pygame.image.load('фото/БЛ.png').convert_alpha()
game_over = pygame.image.load('фото/game_over.png').convert_alpha()
albus = pygame.image.load('фото/albus.png').convert_alpha()
#иконка = pygame.image.load('фото/иконка.png')


vse_albus = []

#окно
экран = pygame.display.set_mode((1050, 540))
pygame.display.set_caption("Игра")
#pygame.display.set_icon(иконка)

#музыка
pygame.mixer.music.play(-1)

#главный цыкл
while mik:
    if x >= 1000:
        bly = random.randint(100, 400)
    
    текст2 = шрифт.render('жизней ' + str(Ж), False, Ч)
    БЛ_К = (x, bly)
    if mikii:
        текст = шрифт.render('очков ' + str(z), False, Ч)
        rass_x = random.randint(50, 850)
        rass_y = random.randint(0, 500)
        mikii = False
    if fff == 0:
        экран.blit(поле, (0, 0))
    if fff == 10:
        экран.blit(pole, (0, 0))
    if fff == 100:
        экран.blit(pole2, (0, 0))
    if fff == 1000:
        экран.blit(pole3, (0, 0))
    экран.blit(текст, (50, 10))
    экран.blit(rass, (rass_x, rass_y))
    экран.blit(БЛ, БЛ_К)
    экран.blit(текст2, (900, 100))
#анимации в зависимости от ходьбы
    mikee = pygame.key.get_pressed()
    if mikee[pygame.K_LEFT]:
        экран.blit(П_Лево[mike], (a, b))
    elif mikee[pygame.K_RIGHT]:
        экран.blit(П_Право[mike], (a, b))
    elif mikee[pygame.K_DOWN] and b < 400:
        экран.blit(П_Вперед[mike], (a, b))
    elif mikee[pygame.K_UP]:
        экран.blit(П_Зад[mike], (a, b))
    else:
        экран.blit(П_Вперед[0], (a, b))

        
    if fff == 0:
        if z == 7:
            fff = 10
            z = 0
    if fff == 10:
        if z == 10:
            fff = 100
            z = 0
    if fff == 100:
        if z == 13:
            fff = 1000
            z = 0
    if z == 15:
        pygame.mixer.music.stop()
        break
            
    if vse_albus:
        for (i, el) in enumerate (vse_albus):
            экран.blit(albus, el)
            el.x -= 21
            time.sleep(0.001)
 
        else:
            if el.x < -20:
                vse_albus.pop(i)
                print('dell')
                yx = random.randint(100, 400)

            if xigrok.colliderect(el):
                Ж = Ж + 1
                pygame.mixer.music.stop()
                albuswav.play()
                a = 600
                b = 150
                vse_albus.pop(i)
                time.sleep(1)
                pygame.mixer.music.play(-1)
                yx = random.randint(100, 400)
                print("+ж")
    

    #
    xigrok = П_Вперед[0].get_rect(topleft=(a, b))
    xrass = rass.get_rect(topleft=(rass_x, rass_y))
    Х_БЛ = БЛ.get_rect(topleft=(БЛ_К))
    if xigrok.colliderect(xrass):
        print("+1")
        mikii = True
        z = z + 1
    if xigrok.colliderect(Х_БЛ):
        if Ж == 0:
            pygame.mixer.music.stop()
            экран.blit(game_over, (0, 0))
            iii.play()
            pygame.display.update()
            time.sleep(10)
            pygame.quit()
            mik = False
        else:
            pygame.mixer.music.stop()
            экран.blit(game_over, (0, 0))
            экран.blit(текст2, (900, 100))
            iii.play()
            pygame.display.update()
            time.sleep(10)
            pygame.mixer.music.play(-1)
            Ж = Ж - 1
            a = 600
            b = 150
            x = 50
            print("-ж")
        

    
#прыжок
    if mikee[pygame.K_SPACE]:
        for i3 in range(101):
            b = b - 1
            pygame.display.update()
            экран.blit(поле, (0, 0))
            экран.blit(П_Вперед[0], (a, b))
            time.sleep(0.001)
        for i3 in range(101):
            b = b + 1
            pygame.display.update()
            экран.blit(поле, (0, 0))
            экран.blit(П_Вперед[0], (a, b))
            time.sleep(0.001)
    
    #передвижение
    if mikee[pygame.K_LEFT]:# and a > 50:
        a = a - 15
    elif mikee[pygame.K_RIGHT]:# and a < 950:
        a = a + 15
    elif mikee[pygame.K_UP]:# and b > 20:
        b = b - 15
    elif mikee[pygame.K_DOWN]:
        b = b + 15
    elif mikee[pygame.K_RIGHT]:
        a = a + 15
    if a > 1070:
        a = 100
    elif a < -50:
        a = 850
    elif b < -50:
        b = 400

    #меняим картинкы персонажа
    if mike == 3:
        mike = 0
    else:
        mike = mike + 1
    
    #считываем действия
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            mik = False
            pygame.quit()
        if event.type == albus_timer:
            vse_albus.append(albus.get_rect(topleft=(y, yx)))
            
    if x >= 1000:
        x = 10     
    else:          
        x = x + 15

        
    #обнавление экрана
    pygame.display.update()
    mikk.tick(10)


while mik:
    экран.blit(pobeda, (0, 0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            mik = False
            pygame.quit()
            break
    
    pygame.display.update()
    if iii3:
        iii2.play()
        time.sleep(8)
    iii3 = False
    
