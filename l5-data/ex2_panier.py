panier = []

for i in range(0, 3):
    article = input("Choisissez un article : ")
    panier.append(article)

print("Premier panier :", panier)
    
panier.pop()
print("Le client a supprimé le dernier article")

print("Second panier :", panier)
