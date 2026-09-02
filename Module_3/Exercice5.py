import matplotlib.pyplot as plt

mois = [
    "Janvier", "Février", "Mars", "Avril",
    "Mai", "Juin", "Juillet", "Août",
    "Septembre", "Octobre", "Novembre", "Décembre"
]

chiffre_affaires = [
    1250000, 1380000, 1420000, 1350000,
    1510000, 1600000, 1720000, 1680000,
    1810000, 1950000, 2020000, 2250000
]

plt.plot(mois, chiffre_affaires)

plt.title("Évolution du chiffre d'affaires mensuel")
plt.xlabel("Mois")
plt.ylabel("Chiffre d'affaires (FCFA)")

plt.xticks(rotation=43)
plt.tight_layout()

plt.show()
