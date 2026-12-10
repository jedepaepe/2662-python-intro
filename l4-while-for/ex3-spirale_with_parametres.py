import turtle

speed = int(input("Vitesse de réalisation du dessin : "))
nombre_side = int(input("Nombre de côtés : "))
scale = int(input("Echelle des côtés : "))
angle = int(input("Angle : "))

turtle.speed(speed)
for i in range(nombre_side):
    turtle.forward(i * scale)
    turtle.right(angle)
turtle.done()
