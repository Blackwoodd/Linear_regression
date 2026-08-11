# ft_linear_regression

Petit projet d'introduction au machine learning: le programme apprend une regression lineaire pour estimer le prix d'une voiture a partir de son kilometrage.

## Contenu

- `Mandatory/training.py`: entraine le modele avec `data.csv` et sauvegarde `theta0` / `theta1` dans `model.json`.
- `Mandatory/estimatePrice.py`: demande un kilometrage et affiche le prix estime.
- `Bonus/training.py`: meme entrainement que la partie obligatoire.
- `Bonus/estimatePrice.py`: affiche la prediction, la RMSE et un graphique avec les points et la droite de regression.

## Utilisation obligatoire

Depuis la racine du projet:

```bash
python3 Mandatory/estimatePrice.py
```

Avant entrainement, `theta0` et `theta1` valent `0`, donc la prediction vaut `0`.

Pour entrainer le modele:

```bash
python3 Mandatory/training.py
```

Puis relancer une prediction:

```bash
python3 Mandatory/estimatePrice.py
```

## Utilisation bonus

Installer les dependances du bonus:

```bash
python3 -m pip install -r Bonus/requirements.txt
```

Entrainer puis lancer la prediction avec graphique:

```bash
python3 Bonus/training.py
python3 Bonus/estimatePrice.py
```

## Principe

L'hypothese utilisee est:

```text
estimatePrice(mileage) = theta0 + theta1 * mileage
```

Le modele est entraine par descente de gradient. Les deux thetas sont mis a jour simultanement a chaque iteration. Le kilometrage est normalise pendant l'entrainement pour eviter des valeurs trop grandes, puis `theta1` est reconverti pour etre reutilise directement avec des kilometres reels.
