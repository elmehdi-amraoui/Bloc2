prix_conteur = float(input("donner le prix :"))
heure = int(input("saisir l'heure ( 0 à 23 ) :"))
if prix_conteur < 0 or heure < 0 and heure > 23 :
    print("Erreur de saisie !!!")
elif heure >= 20 or heure < 6 :
    