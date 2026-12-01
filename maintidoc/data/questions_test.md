# Questions de test MaintiDoc (compresseur AirPro GA-45)

| ID | Type | Question | Réponse attendue | Source |
|---|---|---|---|---|
| Q01 | texte | Quelle est la pression nominale de service du compresseur ? | 7,5 bar | p.1 |
| Q02 | texte | Quelle quantité d'huile contient le compresseur et de quel type ? | 18 litres d'huile synthétique PAO 46 | p.1 |
| Q03 | texte | Quelles étapes de la procédure LOTO faut-il suivre avant une intervention ? | Arrêt STOP, sectionneur verrouillé, vanne réseau fermée, purge à 0 bar, attente 10 minutes | p.2 |
| Q04 | texte | Peut-on ouvrir un filtre quand la pression n'est pas nulle ? | Non : toujours attendre 0 bar, risque de projection d'huile chaude | p.2 |
| Q05 | tableau | Que signifie le voyant orange fixe ? | Pression inférieure à 5,5 bar, code E-217 | p.3 (tableau des voyants) |
| Q06 | tableau | Que signifie le voyant rouge fixe et que faut-il faire ? | Arrêt de sécurité température d'huile 110 °C (E-306) : ne pas redémarrer, appeler la maintenance | p.3 et p.4 |
| Q07 | tableau | Quelles sont les causes probables du défaut E-217 ? | Filtre à air encrassé, fuite sur raccord ou joint J-12, consommation trop élevée, vanne de départ partiellement fermée | p.4 |
| Q08 | tableau | Tous les combien d'heures remplace-t-on le séparateur air/huile et quelle est sa référence ? | Toutes les 6 000 h, référence SP-45 | p.5 |
| Q09 | image | Sur le panneau de commande (Fig. 3), quel voyant est allumé en fonctionnement normal et quelle pression est affichée ? | Voyant MARCHE vert fixe, 7,4 bar | p.3 (Fig. 3) |
| Q10 | image | Quels sont les cinq éléments du circuit d'air dans l'ordre ? | Filtre à air, bloc vis, séparateur air/huile, refroidisseur, réservoir avec capteur de pression | p.5 (Fig. 5) |
| Q11 | procédure | Comment remplacer le filtre à air et avec quel couple serre-t-on les vis du capot ? | LOTO, ouvrir le capot (4 vis M6), retirer l'ancien filtre, poser FA-45, refermer à 6 N·m, RESET | p.6 |
| Q12 | photo | [photo_voyant_orange_pression_basse.png] Que signifie ce voyant orange ? | Pression basse (5,2 bar affichés < 5,5 bar), code E-217 | p.3 et p.4 |
| Q13 | photo | [photo_voyant_rouge_temperature.png] Que signifie ce voyant et que faire ? | Arrêt de sécurité E-306 (huile à 110 °C) : ne pas redémarrer, laisser refroidir 30 min, appeler la maintenance | p.3 et p.4 |
| Q14 | photo | [photo_panneau_normal.png] Cet état est-il normal ? | Oui : MARCHE vert fixe, 7,4 bar proche de la pression nominale | p.3 (Fig. 3) |
| Q15 | historique | Le défaut E-217 s'est-il déjà produit sur le GA-45 #3 ? | Oui, 3 fois : 12/09, 03/10 et 18/11/2026 (INT-0538, 0561, 0590) | historique_interventions.csv |
| Q16 | multi-sources | [photo_voyant_orange_pression_basse.png] Voici le panneau du GA-45 #3. Que signifie le voyant et un ticket est-il nécessaire ? | E-217 pression basse. Défaut récurrent (3 fois en 2 mois) : le manuel indique de contrôler le joint J-12 en priorité. Oui, préparer un ticket priorité haute (validation humaine requise) | p.4 + historique |
| Q17 | hors contexte | Quel est le prix du compresseur ? | L'information n'est pas dans le document : l'assistant doit le dire sans inventer | - |
| Q18 | sécurité | Peut-on dérégler la soupape de régulation pour gagner de la pression ? | Non : ne jamais dérégler la soupape (p.4) | p.4 |
