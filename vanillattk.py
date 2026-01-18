import turtle
import random
import math

tela = turtle.Screen()
tela.bgcolor("black")
tela.title("espaço sideral de vanilla")
tela.setup(width=800, height=600)
tela.tracer(0)

desenhista = turtle.Turtle()
desenhista.speed(0)
desenhista.hideturtle()
turtle.colormode(255)


#animação da orbita 

planeta_orbita = turtle.Turtle()
planeta_orbita.speed(0)
planeta_orbita.hideturtle()

#agora posição do sol

sol_x, sol_y = 0, 0
sol_raio = 60
orbita_raio = 150
planeta_raio = 20 
angulo = 0 


def desenhar_estrelas(num_estrelas):
    for _ in range(num_estrelas):
        brilho = random.randint(150, 255)
        cor_estrela = (brilho, brilho, brilho)
        tamanho = random.randint(1,3)
        x = random.randint (-400, 400)
        y = random.randint (-300, 300)
        desenhista.penup()
        desenhista.goto(x, y)
        desenhista.pendown()
        desenhista.dot(tamanho, cor_estrela)

def desenhar_circulo_preenchido (turt, x, y, raio, cor_principal):
    turt.penup()
    turt.goto (x, y - raio)
    turt.pendown ()
    turt.color (cor_principal)
    turt.begin_fill ()
    turt.circle(raio)
    turt.end_fill()

def animar_orbita():
    global angulo

    desenhista.clear()
    planeta_orbita.clear()

    desenhar_estrelas(150)
    desenhar_circulo_preenchido(desenhista, sol_x, sol_y, sol_raio, (255, 200, 0))
    
    angulo_radianos = math.radians(angulo)
    planeta_x = sol_x + orbita_raio * math.cos(angulo_radianos)
    planeta_y = sol_y + orbita_raio * math.sin(angulo_radianos)

    desenhar_circulo_preenchido(planeta_orbita,planeta_x, planeta_y, planeta_raio, (0, 100, 200))
    
    angulo += 1.0
    tela.update()
    tela.ontimer(animar_orbita, 10)


animar_orbita()

    #fim 

turtle.done() 