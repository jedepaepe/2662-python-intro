import turtle

nombre = int(input("Nombre de carrés : "))
taille = int(input("Côté du plus grand carré : "))
speed = int(input("Vitesse d'exécution : "))

turtle.speed(speed)
for i in range(1, nombre + 1):
    cote = taille * i / nombre

    # se placer au coin inférieur gauche, sans dessiner
    turtle.penup()
    turtle.goto(-cote / 2, -cote / 2)
    turtle.pendown()

    # dessiner le carré
    for j in range(4):
        turtle.forward(cote)
        turtle.left(90)

turtle.done()