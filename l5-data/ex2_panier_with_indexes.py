panier = []

for i in range(0, 3):
    article = input("Choisissez un article : ")
    panier.append(article)

for i, p in enumerate(panier):
    print(f"L'article {i+1} est {p}.")
    
panier.pop()

print("Le client a supprimé le dernier article")
for i, p in enumerate(panier):
    print(f"L'article {i+1} est {p}.")

