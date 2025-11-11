from article import Article

a1 = Article("A001", "Clavier mécanique", 79.99, 10)
a2 = Article("A002", "Souris sans fil", 49.90, 25)
a3 = Article("A003", "Écran 27 pouces", 229.00, 5)

articles = [a1, a2, a3]

for a in articles:
    print(a)

total = sum(a.valeur_stock() for a in articles)
print(f"Valeur d’inventaire : {total:.2f} €")

a1.approvisionner(5)
a2.approvisionner(10)
