# Démo d'ouverture — « AI can code, but can it think? »

## L'expérience

On demande à une IA, sans autre précision :

```
Écris un programme Python qui calcule la moyenne des notes d'une classe.
```

Elle répond typiquement par deux lignes (`python/moyenne_naive.py`) :

```python
def calculer_moyenne(notes):
    return sum(notes) / len(notes)
```

## Ce qui se passe avec de vraies données

Résultats obtenus avec `python3 moyenne_naive.py` :

| Cas | Données | Résultat | Problème |
|---|---|---|---|
| Normal | `[12, 15, 9, 17, 11]` | `12.80` | Aucun |
| Note négative | `[12, -5, 14]` | `7.00` | Faux, sans message |
| Note > 20 | `[12, 25, 14]` | `17.00` | Faux, sans message |
| Liste vide | `[]` | `ZeroDivisionError` | Plantage |
| Texte | `["12", 14, 15]` | `TypeError` | Plantage |
| Valeur manquante | `[12, None, 15]` | `TypeError` | Plantage |
| Doublon (E02 saisi deux fois) | `[12, 18, 18, 10]` | `14.50` au lieu de `13.33` | Faux, sans message |

Les plantages se voient. Les erreurs silencieuses, elles, passent inaperçues : ce sont les plus dangereuses.

## La leçon

L'IA ne s'est pas trompée : elle a répondu à une question incomplète. Les règles manquantes (notes entre 0 et 20, que faire d'une absence, qu'est-ce qu'un doublon) ne sont pas du code. Ce sont des décisions à prendre et à écrire.

`python/moyenne_robuste.py` commence par ces règles (R1 à R7), écrites **avant** le code. Ce n'est pas le code qui est plus intelligent : c'est la question qui est plus précise.

## Lancer

```bash
cd python
python3 moyenne_naive.py
python3 moyenne_robuste.py
python3 -m unittest -v test_moyenne
```

Les 20 tests de `test_moyenne.py` documentent à la fois les défauts de la version naïve et le comportement attendu de la version réfléchie.

**Exercice** : demandez à une IA d'écrire la fonction avec les règles R1 à R7 dans votre prompt, puis vérifiez sa réponse avec ces tests.
