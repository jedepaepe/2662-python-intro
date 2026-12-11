import turtle
import random

# 1. Saisie contrôlée (while)
etages = int(input("Combien d'étages (3 à 6) ? "))
while etages < 3 or etages > 6:
    etages = int(input("Entre 3 et 6, s'il vous plaît : "))

turtle.speed(0)
turtle.bgcolor("midnight blue")
turtle.penup()

# 2. Le tronc : un rectangle
turtle.goto(-15, -150)
turtle.color("saddle brown")
turtle.begin_fill()
for i in range(2):
    turtle.forward(30)
    turtle.left(90)
    turtle.forward(50)
    turtle.left(90)
turtle.end_fill()

# 3. Le feuillage : des triangles de plus en plus petits
turtle.color("forest green")
for i in range(etages):
    largeur = 60 + (etages - 1 - i) * 35
    y = -100 + i * 45
    turtle.goto(-largeur / 2, y)
    turtle.begin_fill()
    for cote in range(3):
        turtle.forward(largeur)
        turtle.left(120)
    turtle.end_fill()

# 4. L'étoile, au-dessus du dernier triangle (hauteur d'environ 52)
sommet = -100 + (etages - 1) * 45 + 52
turtle.goto(-20, sommet + 15)
turtle.color("gold")
turtle.begin_fill()
for i in range(5):
    turtle.forward(40)
    turtle.right(144)
turtle.end_fill()

# 5. La neige
for flocon in range(80):
    x = random.randint(-300, 300)
    y = random.randint(-200, 250)
    turtle.goto(x, y)
    turtle.dot(random.randint(3, 8), "white")

turtle.hideturtle()
turtle.done()