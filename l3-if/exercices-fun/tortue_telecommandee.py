import turtle

# Placer la cible (en blanc, pour ne pas laisser de trace)
turtle.color("white")
turtle.forward(100)
turtle.left(90)
turtle.forward(100)
turtle.dot(40, "red")
turtle.backward(100)     # retour au départ
turtle.right(90)
turtle.backward(100)
turtle.color("black")

# Commande 1
c1 = input("Commande 1 (a = avancer, g = gauche, d = droite) : ")
if c1 == "a":
    turtle.forward(100)
elif c1 == "g":
    turtle.left(90)
elif c1 == "d":
    turtle.right(90)

# Commande 2
c2 = input("Commande 2 : ")
if c2 == "a":
    turtle.forward(100)
elif c2 == "g":
    turtle.left(90)
elif c2 == "d":
    turtle.right(90)

# Commande 3
c3 = input("Commande 3 : ")
if c3 == "a":
    turtle.forward(100)
elif c3 == "g":
    turtle.left(90)
elif c3 == "d":
    turtle.right(90)

# Résultat
if c1 == "a" and c2 == "g" and c3 == "a":
    print("Cible atteinte, bravo !")
else:
    print("Raté, essayez encore !")

turtle.done()
