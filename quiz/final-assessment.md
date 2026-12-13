# Évaluation finale — 5 questions

*Essayez de répondre seul avant de regarder les réponses dans `answer-key.md`.*

**Q1.** Une IA vous propose cette fonction pour vérifier qu'un mot de passe contient **au moins 8 caractères** :

```python
def assez_long(mot_de_passe):
    return len(mot_de_passe) > 8
```

Quel test révèle l'erreur ?
- A. `"abc"` (3 caractères)
- B. `"abcdefgh"` (exactement 8 caractères)
- C. `"abcdefghijklmnop"` (16 caractères)
- D. Aucun : la fonction est correcte.

**Q2.** Dans la borne de l'atelier 1, un développeur écrit les règles dans cet ordre : (1) si solde ≥ prix, retirer le prix ; (2) si la carte est expirée, refuser. Une passagère pose une carte expirée avec 2 000 FCFA. Que se passe-t-il ?
- A. Elle est refusée et sa carte n'est pas débitée.
- B. Elle est débitée de 300 FCFA puis refusée.
- C. Elle monte et paie normalement.
- D. La borne plante.

**Q3.** Quel prompt a le plus de chances de produire une répartition correcte **et vérifiable** ?
- A. « Répartis ces étudiants en groupes équilibrés. »
- B. « Tu es un expert. Fais la meilleure répartition possible. »
- C. « Voici les données. Contraintes obligatoires : … Objectifs : … Vérifie d'abord la faisabilité. Donne un tableau, puis vérifie chaque contrainte une par une. »
- D. « Répartis vite, je dois rendre ça dans 10 minutes. »

**Q4.** L'IA termine sa réponse par : « J'ai vérifié : toutes les contraintes sont respectées. » Quelle est la meilleure réaction ?
- A. La croire : elle a dit qu'elle avait vérifié.
- B. Lui demander de vérifier une seconde fois, puis la croire.
- C. Vérifier soi-même, avec des tests ou un vérificateur, au moins les contraintes les plus risquées.
- D. Abandonner l'IA définitivement.

**Q5.** Une fonction doit calculer la moyenne d'une liste de notes. La liste est vide. Que doit-elle faire ?
- A. Retourner 0, c'est plus simple.
- B. Planter avec une division par zéro, c'est le comportement normal de Python.
- C. C'est une décision de spécification : la règle doit être choisie et écrite (par exemple, signaler explicitement qu'aucune note n'est disponible), plutôt que laissée au hasard.
- D. Retourner 10, la moyenne de l'intervalle 0–20.
