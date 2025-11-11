from cercle import Cercle

c = Cercle(3)
print("Périmètre :", c.perimetre)  # 2πr
print("Surface :", c.surface)      # πr²

try:
    c.rayon = -5
except ValueError as e:
    print("Erreur capturée :", e)

# Test de la méthode agrandir
c.agrandir(10)
print("Nouveau rayon après +10% :", c.rayon)
print("Nouveau périmètre :", c.perimetre)
