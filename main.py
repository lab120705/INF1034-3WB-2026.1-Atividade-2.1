from turtle import *

t = Turtle()

# Desenhando o quadrado

t.color("black")
t.begin_fill()
t.fillcolor("red")
for _ in range(3):
    t.forward(200)
    t.left(90)

t.end_fill()



# Comeco do plano cartesiano
t.pu()
t.goto(0, 0)
t.pd()

t.forward(300)
t.stamp()

t.pu()
t.goto(-300, 0)
t.pd()
t.right(90)
t.stamp()
t.left(180)
t.forward(300)
t.forward(300)
t.stamp()
t.pu()
t.goto(0, 300)
t.pd()
t.left(90)
t.stamp()
t.right(180)
t.forward(300)

color = textinput("obter cor", "digite a cor desejada:")

t  .color("black")
tt  .begin_fill()
tt.  fillcolor(color)
t  .circle(50)
t.  end_fill()

mainloop()

















