note = float(input("saisir votre note :"))
if note >= 16 and note <= 20:
    print("Très bien.")
elif note < 16 and note >=14 :
    print("Bien")
elif note < 14 and note >= 12:
    print("Assez Bien")
elif note < 12 and note >= 10:
    print("Passable")
elif note < 10 and note >= 0:
    print("Non admet")
else:
    print("note invalide")

