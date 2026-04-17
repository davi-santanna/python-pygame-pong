from PPlay.window import *
from PPlay.sprite import *
from PPlay.collision import *


janela = Window(800, 600)
janela.set_title("Jogo")
janela.set_background_color((0, 0, 100))
janela.update()
teclado = janela.get_keyboard()

bola = Sprite("/home/aluno/Documentos/jogo_lab_pong/bola.png")
barra1 = Sprite("/home/aluno/Documentos/jogo_lab_pong/barra.png")
barra2 = Sprite("/home/aluno/Documentos/jogo_lab_pong/barra.png")
barra_um_1 = Sprite("/home/aluno/Documentos/jogo_lab_pong/barra_menor.png")
barra_um_2 = Sprite("/home/aluno/Documentos/jogo_lab_pong/barra_menor.png")
barra_dois_1 = Sprite("/home/aluno/Documentos/jogo_lab_pong/barra_menor.png")
barra_dois_2 =Sprite("/home/aluno/Documentos/jogo_lab_pong/barra_menor.png")


barra1.x = 10
barra1.y = janela.height / 2 - barra1.height / 2

barra2.x = janela.width  -10- barra2.width
barra2.y = janela.height / 2 - barra2.height / 2


barra_um_1.x = 10
barra_um_1.y = (janela.height / 2) - 125 

barra_um_2.x = 10
barra_um_2.y = (janela.height / 2) + 75

barra_dois_1.x = janela.width - 10 - barra_dois_1.width
barra_dois_1.y = (janela.height / 2) - 125

barra_dois_2.x = janela.width - 10 - barra_dois_2.width
barra_dois_2.y = (janela.height / 2) + 75


bola.x = janela.width / 2 - bola.width / 2
bola.y = janela.height / 2 - bola.height / 2
velx = 300
vely = 300
vel_barras = 300

#contador 
contador = 0

#gameloop
while True:
    
    janela.set_background_color((0, 0, 100))

    dt = janela.delta_time()
    bola.x = bola.x + velx * dt
    bola.y = bola.y + vely * dt


#	'se bola bate na parede
    if (bola.x <= 0) or (bola.x >= janela.width-bola.width):
        bola.x = janela.width/2 - bola.width/2
        bola.y = janela.height/2 - bola.height / 2
        velx = 0
        vely = 0
        contador = 0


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
        
    if contador <=2:

    #colisoes bola com barras
        if Collision.collided(bola, barra1):

            velx = abs(velx)
            bola.x = barra1.x + barra1.width + 1
            contador += 1
            

        if Collision.collided(bola, barra2):
            velx = -abs(velx)
            bola.x = barra2.x - bola.width - 1
            contador += 1
            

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

        barra2.draw()
        barra1.draw()


    elif contador > 2:
        barra_um_1.draw()
        barra_um_2.draw()
        barra_dois_1.draw()
        barra_dois_2.draw()


        if teclado.key_pressed("up"):
            if barra_um_1.y > 0:
                barra_um_1.y -= vel_barras * dt
                barra_um_2.y -= vel_barras * dt

        if teclado.key_pressed("down"):
            if barra_um_2.y < janela.height - barra_um_2.height:
                barra_um_1.y += vel_barras * dt
                barra_um_2.y += vel_barras * dt

        centro_ia = (barra_dois_1.y + barra_dois_2.y + barra_dois_2.height) / 2
        
        if bola.y + bola.height / 2 > centro_ia:
            barra_dois_1.y += (vel_barras * 0.6) * dt
            barra_dois_2.y += (vel_barras * 0.6) * dt
        else:
            barra_dois_1.y -= (vel_barras * 0.6) * dt
            barra_dois_2.y -= (vel_barras * 0.6) * dt


        if barra_dois_1.y < 0:
            distancia = barra_dois_2.y - barra_dois_1.y
            barra_dois_1.y = 0
            barra_dois_2.y = distancia

        if barra_dois_2.y > janela.height - barra_dois_2.height:
            distancia = barra_dois_2.y - barra_dois_1.y
            barra_dois_2.y = janela.height - barra_dois_2.height
            barra_dois_1.y = barra_dois_2.y - distancia

        
        if Collision.collided(bola, barra_um_1) or Collision.collided(bola, barra_um_2):
            velx = abs(velx)
            bola.x = barra_um_1.x + barra_um_1.width + 1
      
        if Collision.collided(bola, barra_dois_1) or Collision.collided(bola, barra_dois_2):
            velx = -abs(velx)
            bola.x = barra_dois_1.x - bola.width - 1
    bola.draw()
    janela.update()