from turtle import *

t = Turtle()



# Comeco do plano cartesiano
t.pu()
t.goto(0, 0)
t.pd()


t.fd(300)
t.stamp()
t.goto(0, 0)
t.pd()
t.lt(90)
t.fd(300)
t.stamp()
t.goto(0, 0)
t.pd()
t.lt(90)
t.fd(300)
t.stamp()
t.goto(0, 0)
t.pd()
t.lt(90)
t.fd(300)
t.stamp()

# pentagono

color = textinput("Obter cor","Digite a cor desejada:")

t.pu()
t.goto(-150,-150)
t.pd()
t.color("purple")
t.begin_fill()
t.fillcolor(color)
for _ in range(5):
       t.fd(108)
       t.right(72)
t.end_fill()

# triangulo

color = textinput("Obter cor","Digite a cor desejada:")

t.pu()
t.goto(150,150)
t.pd()
t.color("blue")
t.begin_fill()
t.fillcolor(color)
for _ in range(3):
      t.fd(100)
      t.lt(120)    
t.end_fill()

# octogono

color = textinput("Obter cor","Digite a cor desejada:")

t.pu()
t.goto(375,-150)
t.pd()
t.color("green")
t.begin_fill()
t.fillcolor(color)
for _ in range(8):
       t.fd(135)
       t.right(45)
t.end_fill()

# hexagono

color = textinput("Obter cor","Digite a cor desejada:")

t.pu()
t.goto(-150,150)
t.pd()
t.color("red")
t.begin_fill()
t.fillcolor(color)
for _ in range(6):
      t.right(60)
      t.fd(90)
t.end_fill()

#espiral

t.penup()
t.goto(250, 250) 
t.pendown()

for i in range(100):
    t.forward(i)
    t.right(45)


mainloop()

















