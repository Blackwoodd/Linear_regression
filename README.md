# ft_linear_regression

Projet d'introduction au machine learning realise dans le cadre de 42.

L'objectif est de construire un modele de regression lineaire capable d'estimer le prix d'une voiture a partir de son kilometrage. Le projet reste volontairement simple: aucune librairie de machine learning n'est utilisee, afin de montrer clairement le fonctionnement de l'entrainement, de la prediction et de la sauvegarde du modele.

## Contenu du projet

- `training.py`: entraine le modele avec les donnees de `data.csv`, puis sauvegarde les parametres appris dans `model.json`.
- `estimatePrice.py`: charge le modele sauvegarde et demande un kilometrage a l'utilisateur pour estimer un prix.
- `data.csv`: jeu de donnees contenant des couples `km,price`.
- `model.json`: fichier de sortie contenant `theta0` et `theta1`.

## Utilisation

Depuis la racine du projet, lancer d'abord l'entrainement:

```bash
python3 training.py
```

Le script lit `data.csv`, calcule les parametres du modele, puis les ecrit dans `model.json`.

Ensuite, lancer une prediction:

```bash
python3 estimatePrice.py
```

Le programme demande une valeur de kilometrage, puis affiche le prix estime.

Si `model.json` n'existe pas encore, les deux parametres du modele valent `0`, donc la prediction retournera `0`.

## Principe mathematique

Le modele utilise une hypothese lineaire:

```text
estimatePrice(mileage) = theta0 + theta1 * mileage
```

Dans cette formule:

- `theta0` correspond a l'ordonnee a l'origine, c'est-a-dire le prix estime lorsque le kilometrage vaut `0`.
- `theta1` correspond a la pente de la droite, c'est-a-dire l'impact du kilometrage sur le prix estime.
- `mileage` est le kilometrage donne en entree par l'utilisateur.

## Entrainement du modele

Le modele est entraine avec une descente de gradient.

A chaque iteration, le programme:

1. calcule le prix estime pour chaque voiture du jeu de donnees;
2. mesure l'erreur entre le prix estime et le prix reel;
3. met a jour `theta0` et `theta1` dans la direction qui reduit cette erreur.

Les deux parametres sont mis a jour simultanement, ce qui evite qu'un calcul utilise une valeur deja modifiee pendant la meme iteration.

## Normalisation

Les valeurs de kilometrage sont beaucoup plus grandes que les prix manipules par le modele. Pour rendre l'apprentissage plus stable, le kilometrage est divise par `100000` pendant l'entrainement.

Une fois l'entrainement termine, `theta1` est reconverti afin que le modele sauvegarde puisse etre utilise directement avec un kilometrage reel, par exemple `120000`.

## Competences mises en pratique

Ce projet met en avant plusieurs bases importantes du machine learning et du developpement:

- implementation d'une regression lineaire sans librairie externe;
- comprehension de la fonction d'hypothese et des parametres `theta0` / `theta1`;
- entrainement par descente de gradient;
- normalisation de donnees pour stabiliser l'apprentissage;
- lecture d'un fichier CSV;
- sauvegarde et rechargement d'un modele avec JSON;
- separation entre la phase d'entrainement et la phase de prediction.

## Exemple de workflow

```bash
python3 training.py
python3 estimatePrice.py
```

Exemple d'entree utilisateur:

```text
Give me a km value to predict the price: 120000
```

Le programme affiche alors le prix estime par le modele pour une voiture ayant `120000` kilometres.
