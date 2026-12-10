import turtle
speed = 0
nombre_side = 150
scale = 5
angle = 91

turtle.speed(speed)
for i in range(nombre_side):
    turtle.forward(i * scale)
    turtle.right(angle)
turtle.done()
