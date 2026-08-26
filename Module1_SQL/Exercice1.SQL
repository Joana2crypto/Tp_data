SELECT identifiant, nom, ville, date_inscription
FROM clients
WHERE ville = 'Paris'
AND date_inscription >= DATE_SUB(CURDATE(), INTERVAL 6 MONTH);gi