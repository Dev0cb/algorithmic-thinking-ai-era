# Algorithmic Thinking in the AI Era
### Think Before You Prompt. Understand Before You Code.

Ressources du webinaire animé par **Malick BA** le 13 décembre 2026, organisé par **INSPICODE** et le **CESI**.

L'IA rend la génération de code accessible. Mais une solution ne se résume pas à du code qui s'exécute : il faut comprendre le problème, identifier les contraintes, anticiper l'imprévu et vérifier le résultat. Ce dépôt contient tout le matériel pour continuer à travailler ces réflexes.

> *In the AI era, your greatest advantage is not how fast you can generate code. It is how well you can think.*

## Par où commencer

1. **[`fiche-memo.pdf`](fiche-memo.pdf)** — l'essentiel du webinaire sur une page.
2. **[`ressources/five-learning-prompts.md`](ressources/five-learning-prompts.md)** — 5 prompts pour apprendre avec l'IA sans qu'elle réfléchisse à votre place.
3. **[`ressources/seven-day-learning-plan.md`](ressources/seven-day-learning-plan.md)** — 45 minutes par jour pendant une semaine.

## Contenu

| Dossier / fichier | Ce que vous y trouvez |
|---|---|
| [`slides.pdf`](slides.pdf) | Les slides du webinaire |
| [`fiche-memo.pdf`](fiche-memo.pdf) | Fiche mémo d'une page |
| [`ressources/`](ressources/) | Les 5 prompts, glossaire français / anglais, document de révision, récapitulatif des ateliers, plan de 7 jours |
| [`demo-moyenne/`](demo-moyenne/) | La démo d'ouverture : un calcul de moyenne « parfait »… qui donne de faux résultats |
| [`atelier-1-borne/`](atelier-1-borne/) | Atelier 1 : concevoir les règles d'une borne de paiement de bus (cas fictif) |
| [`atelier-2-repartition/`](atelier-2-repartition/) | Atelier 2 : répartir 30 étudiants en groupes de TD, prompt naïf contre pensée algorithmique |
| [`quiz/`](quiz/) | Les quiz du webinaire et leurs corrigés expliqués |
| [`bibliography.md`](bibliography.md) | Bibliographie commentée (17 références vérifiées) |

Dans chaque atelier : `student-handout.md` (l'énoncé), `solution.md` (le corrigé détaillé), `pseudocode.md`, et un dossier `python/` avec le code et ses tests.

**Conseil** : refaites chaque atelier sur papier **avant** d'ouvrir la solution.

## Lancer le code

Python 3.10 ou plus récent, aucune bibliothèque à installer.

```bash
cd demo-moyenne/python
python3 moyenne_naive.py              # la version « générée » et ses erreurs
python3 moyenne_robuste.py            # la version réfléchie
python3 -m unittest -v test_moyenne   # 20 tests

cd ../../atelier-1-borne/python
python3 borne.py
python3 -m unittest -v test_borne     # 20 tests

cd ../../atelier-2-repartition/python
python3 repartition.py
python3 -m unittest -v test_repartition   # 19 tests
```

Sous Windows, remplacez `python3` par `python` ou `py`.

## Avertissements

- **Atelier 1** : les tarifs, délais et règles sont **inventés** pour l'exercice. Ils ne représentent ni les tarifs ni le règlement officiels de Dakar Dem Dikk.
- **Atelier 2** : tous les étudiants sont **fictifs**.
- Le découpage en « 4 piliers » est un cadre pédagogique, pas une classification officielle de l'informatique.

## Licence

- Code (`*.py`) : [MIT](LICENSE)
- Textes, slides et fiches : [CC BY 4.0](LICENSE-CONTENT.md). Vous pouvez les réutiliser et les adapter en citant l'auteur.

Les logos d'INSPICODE et du CESI qui apparaissent dans les slides appartiennent à leurs propriétaires et ne sont pas couverts par ces licences.

## Contact

Malick BA — Distributed Systems Engineer · Data Engineer · AI Engineer
Portfolio : <https://malickba.me> · LinkedIn : <https://www.linkedin.com/in/malick-ba-519002333/> · GitHub : <https://github.com/Dev0cb>

Une erreur, une question, une idée ? Ouvrez une *issue* sur ce dépôt.
