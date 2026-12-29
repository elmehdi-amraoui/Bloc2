i = 0
nbr1 = int(input(f"donner le nombre num {i+1} :"))
nbr2 = int(input(f"donner le nombre num {i+2} :"))
produit = nbr1 * nbr2
if nbr1 < 0 and nbr2 <0 or nbr1 > 0 and nbr2 > 0:
    print(f"le premier nombre : {nbr1}")
    print(f"le deuxième nombre : {nbr2}")
    print("le Produit est {nbr1}x{nbr2} = {produit}. Il est positif.")
    print("Produit négatif. ")
elif nbr1 < 0 and nbr2 > 0 or nbr1 > 0 and nbr2 < 0 :
    print(f"le premier nombre : {nbr1}")
    print(f"le deuxième nombre : {nbr2}")
    print("le Produit est {nbr1}x{nbr2} = {produit}. Il est négatif.")
else:
    print(f"le premier nombre : {nbr1}")
    print(f"le deuxième nombre : {nbr2}")
    print(f"le Produit est {nbr1}x{nbr2} = {produit}. Il est nul.")

