import turtle

nombre = int(input("Nombre de cercles : "))
rayon_max = int(input("Rayon du plus grand cercle : "))
speed = int(input("Vitesse d'exécution : "))

for i in range(1, nombre + 1):
    rayon = rayon_max * i / nombre

    # turtle.circle() part du bas du cercle : on se place donc en (0, -rayon)
    turtle.penup()
    turtle.goto(0, -rayon)
    turtle.pendown()

    turtle.circle(rayon)

turtle.hideturtle()
turtle.done()
