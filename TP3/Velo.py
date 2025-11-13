debut = int(input("Heure début : "))
fin = int(input("Heure fin : "))

if debut < 0 or debut > 24 or fin < 0 or fin > 24:
    print("Les heures doivent être comprises entre 0 et 24 ")
elif debut == fin:
    print("l’heure de fin est identique à l’heure de début")
elif debut > fin:
    print("le début de la location est après la fin")
else:
    tarif1 = 0
    tarif2 = 0

    for i in range(debut, fin):
        if (0 <= i < 7) or (17 <= i < 24):
            tarif1 += 1
        elif 7 <= i < 17:
            tarif2 += 1

    prix1 = tarif1 * 1.0
    prix2 = tarif2 * 2.0
    total = prix1 + prix2

    print("Vous avez loué votre vélo pendant")

    if tarif1 > 0:
        print(str(tarif1) + " heure(s) au tarif horaire de 1.0 euro(s)")
    if tarif2 > 0:
        print(str(tarif2) + " heure(s) au tarif horaire de 2.0 euro(s)")

    print("Le montant total à payer est de " + str(total) + " euro(s).")