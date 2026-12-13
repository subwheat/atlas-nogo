# PLAN QB1 (scellé avant calcul) — Claude, 13 déc. 2026, ~20:45 Paris
Objet : fréquence de réussite du lecteur « quatre bits » (note ChatGPT, p. 1–2), e = 1, h = 5.
Population : pour chaque X impair de 101 à 199, tous les départs primitifs a < b, a + b = c ≤ X, c impair.
Mesure : B = plus petite position admise par la page 2 (2^B > max((X−2)^m, X^m/(4m−1), X^(m/2)), m = 32).
Un départ « réussit » s'il existe j < L et un premier p > X, p | d_j, dont les lectures B, 1, h+2 passent le test.
Par la preuve, cela équivaut à c = X, j = 5, d_5 premier ≥ 2^B. Je compte donc : départs de somme X avec d_5 premier (PARI isprime) et d_5 ≥ 2^B, et je vérifie que le bit rendu = A.
Témoin : aucun (c'est un dénombrement, pas un test d'effet).
Pari : part des départs de somme X qui réussissent entre 0,3 % et 1,5 % (densité des premiers de 230 bits ≈ 2/159, fois P(|cos| assez grand) ≈ 1/2 à 1/3) ; part de la population entière < 0,01 %.
Aussi, contrôle (pas test) : formule de la page 6 sur tous les départs c ≤ 99, 1 ≤ j < k ≤ 5.
