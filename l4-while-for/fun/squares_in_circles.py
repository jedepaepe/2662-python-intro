import turtle

nombre = int(input("Nombre de niveaux (cercle + carré) : "))
rayon = int(input("Rayon du plus grand cercle : "))
speed = int(input("Vitesse d'exécution : "))

turtle.speed(speed)
for i in range(nombre):
    # le cercle : on part du point le plus bas, en (0, -rayon)
    turtle.penup()
    turtle.goto(0, -rayon)
    turtle.pendown()
    turtle.circle(rayon)

    # le carré inscrit dans le cercle : ses 4 coins touchent le cercle
    cote = rayon * 2 ** 0.5
    turtle.penup()
    turtle.goto(-cote / 2, -cote / 2)
    turtle.pendown()
    for j in range(4):
        turtle.forward(cote)
        turtle.left(90)

    # le cercle suivant est inscrit dans ce carré : son rayon vaut la moitié du côté
    rayon = cote / 2

turtle.hideturtle()
turtle.done()
