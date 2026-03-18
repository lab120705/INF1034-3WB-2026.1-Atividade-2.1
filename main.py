from turtle import Turtle

t = Turtle()

# Desenhando o quadrado

t.forward(200)
t.left(90)
t.forward(200)
t.left(90)
t.forward(200)
t.left(90)
t.forward(200)
t.pu()
t.goto(200, 300)
t.pd()

# Da pra fazer mais rapido?

t.color("black")
t.begin_fill()
t.fillcolor("red")
for _ in range(3):
    t.forward(200)
    t.left(90)
t.forward(200)
t.end_fill()

# Comeco do plano cartesiano
t.pu()
t.goto(0, 0)
t.pd()

t.forward(300)
t.stamp()

t.pu()
t.goto(-200, 0)
t.pd()


color = textinput("obter cor", "digite a cor desejada:")

t.color("black")
t.begin_fill()
t.fillcolor(color)
t.circle(50)
t.end_fill()















mainloop()


