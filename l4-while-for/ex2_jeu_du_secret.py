nombre_secret = 7
guess = nombre_secret + 1	# truc pour que la condition while soit fausse à la première itération

while guess != nombre_secret:
    guess = int(input("Votre proposition : "))
    if guess < nombre_secret:
        print(f"{guess} est plus petit que le secret\n")
    elif guess > nombre_secret:
        print(f"{guess} est plus grand que le secret\n")

print(f"Bravo, vous avez trouvé le nombre secret {nombre_secret}")

