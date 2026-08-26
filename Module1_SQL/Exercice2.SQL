SELECT produit,
       SUM(quantiter * prix_unitaire) AS chiffre_affaires
FROM ventes
GROUP BY produit
ORDER BY chiffre_affaires DESC
LIMIT 5;