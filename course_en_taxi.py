prix_conteur = float(input("donner le prix :"))
heure = int(input("saisir l'heure ( 0 à 23 ) :"))

if prix_conteur < 0 or (heure < 0 and heure > 23) :
    print("Erreur de saisie !!!")
    prix_conteur = float(input("donner le prix :"))
    heure = int(input("saisir l'heure ( 0 à 23 ) :"))
elif heure >= 20 or heure < 6 :
    a_payer = prix_conteur * 1.5
    print(f"le prix à payer est :{a_payer: .2f} dh.")
else :
    a_payer = prix_conteur
    print(f"le prix à payer est :{a_payer : .2f} dh.")
