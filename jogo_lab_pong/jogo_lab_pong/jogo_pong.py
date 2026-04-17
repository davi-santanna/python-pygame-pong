from PPlay.window import *
from PPlay.sprite import *
from PPlay.collision import *


janela = Window(800, 600)
janela.set_title("Jogo")
janela.set_background_color((0, 0, 100))
janela.update()
teclado = janela.get_keyboard()

bola = Sprite("/media/aluno/PENDRIVE/PyGame/jogo_lab_pong/jogo_lab_pong/bola.png")
barra1 = Sprite("/media/aluno/PENDRIVE/PyGame/jogo_lab_pong/jogo_lab_pong/barra.png")
barra2 = Sprite("/media/aluno/PENDRIVE/PyGame/jogo_lab_pong/jogo_lab_pong/barra.png")

barra1.x = 10
barra1.y = janela.height / 2 - barra1.height / 2

barra2.x = janela.width  -10- barra2.width
barra2.y = janela.height / 2 - barra2.height / 2


bola.x = janela.width / 2 - bola.width / 2
bola.y = janela.height / 2 - bola.height / 2
velx = 300
vely = 300
vel_barras = 300


#gameloop
while True:
    dt = janela.delta_time()
    bola.x = bola.x + velx * dt
    bola.y = bola.y + vely * dt


#	'se bola bate na parede
    if (bola.x <= 0) or (bola.x >= janela.width-bola.width):
        bola.x = janela.width/2 - bola.width/2
        bola.y = janela.height/2 - bola.height / 2
        velx = 0
        vely = 0

#clicar espaco reinicia o jogo
    if bola.x == janela.width/2 - bola.width/2 and bola.y == janela.height/2 - bola.height / 2:
        if teclado.key_pressed('space') == True:
            velx = 300
            vely = 300
            bola.x = bola.x + velx * dt
            bola.y = bola.y + vely * dt

#bola mais rapida se bate no teto\chao
    if (bola.y <= 0) or (bola.y >= janela.height-bola.height):
        vely *= -1
        velx *= 1.03
        


#colisoes bola com barras
    if Collision.collided(bola, barra1):

        velx = abs(velx)
        bola.x = barra1.x + barra1.width + 1

    if Collision.collided(bola, barra2):
        velx = -abs(velx)
        bola.x = barra2.x - bola.width - 1


#IA um pouco mais lenta
    centro_barra2 = barra2.y + barra2.height / 2
    if bola.y + bola.height / 2 > centro_barra2:
        barra2.y += (vel_barras * 0.7) * dt
    else:
        barra2.y -= (vel_barras * 0.7) * dt

#limite das barras
    if barra2.y < 0:
        barra2.y = 0
    if barra2.y > janela.height - barra2.height:
        barra2.y = janela.height - barra2.height

#controle
    if teclado.key_pressed("up") == True:
        if barra1.y >= -20:
            barra1.y -= 0.4

    if teclado.key_pressed("down") == True:
        if barra1.y <= janela.height - barra1.height:
            barra1.y += 0.4




    janela.set_background_color((0, 0, 100))
    bola.draw()

    barra2.draw()
    barra1.draw()


    janela.update()