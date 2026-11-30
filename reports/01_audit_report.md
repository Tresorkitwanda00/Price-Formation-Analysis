# 📋 Rapport d'Audit et de Nettoyage : California Housing

**Projet :** Analyse de la formation des prix immobiliers
**Dataset source :** California Housing Prices (Version Kaggle)
**État actuel :** Dataset prêt pour l'Analyse Exploratoire (EDA)

---

## 1. Contexte et Objectif

Mon objectif dans ce projet n'est pas seulement de faire tourner un algorithme, mais de comprendre la mécanique sous-jacente du marché immobilier. Je cherche à répondre à une question précise :

> *"Le revenu médian des habitants d'un quartier pèse-t-il plus lourd que la taille des logements dans la fixation du prix ?"*

Avant toute modélisation, j'ai audité les données brutes pour m'assurer qu'elles reflétaient fidèlement le marché **résidentiel** et non des artefacts de collecte ou des anomalies structurelles.

---

## 2. Audit Initial : Ce que j'ai découvert

En explorant le fichier brut, j'ai identifié quatre points critiques qui menaçaient la validité de ma future régression linéaire :

1. **Granularité trompeuse :** Une ligne ne représente pas une maison, mais un **district** (census block group). Les variables sont donc des agrégats (médianes ou totaux).
2. **Plafonnement de la cible :** 965 districts (4,68 %) ont une `median_house_value` exactement bloquée à 500 001 $. Il s'agit d'une censure artificielle du recensement de 1990.
3. **Anomalies structurelles :** En créant la variable `AveRooms` (pièces par ménage), j'ai détecté des valeurs aberrantes allant jusqu'à 132 pièces/ménage.
4. **Valeurs manquantes :** 207 valeurs manquantes (1 %) dans la colonne `total_bedrooms`.

---

## 3. Décisions Analytiques et Nettoyage

Voici les choix tranchés que j'ai opérés pour garantir la robustesse de mon modèle, et les justifications que je suis prêt à défendre.

### 3.1. Imputation conditionnelle des valeurs manquantes

* **Action :** J'ai remplacé les `NaN` de `total_bedrooms` par la médiane calculée spécifiquement pour chaque groupe de `ocean_proximity`.
* **Pourquoi :** Une imputation par la médiane globale aurait biaisé les données. La structure des logements en bord de mer n'est pas la même qu'à l'intérieur des terres. Cette méthode préserve la cohérence géographique.

### 3.2. Feature Engineering : Création de `AveRooms`

* **Action :** J'ai calculé `AveRooms = total_rooms / households`.
* **Pourquoi :** La variable brute `total_rooms` est biaisée par la taille du district (un grand district aura mécaniquement plus de pièces). `AveRooms` normalise cette donnée et représente bien mieux la taille typique d'un logement, ce qui est essentiel pour ma problématique.

### 3.3. Exclusion du plafonnement de la variable cible (500 001 $)

* **Action :** J'ai supprimé les 965 districts dont le prix était plafonné.
* **Pourquoi :** La régression linéaire minimise la somme des carrés des erreurs. Garder ces points "collés" au plafond aurait forcé le modèle à aplatir artificiellement la pente de la droite pour les hauts revenus. Cela aurait **sous-estimé** l'impact réel du revenu sur le prix, faussant totalement ma réponse à la problématique.

### 3.4. Conservation du plafonnement des variables explicatives (Revenu à 15.0001)

* **Action :** J'ai conservé les 49 districts dont le revenu était plafonné.
* **Pourquoi :** Contrairement à la cible, ces variables servent à prédire. Même sous-estimé, ce signal indique au modèle qu'il s'agit d'un quartier très riche. Les supprimer m'aurait privé de l'information nécessaire pour évaluer l'impact des hauts revenus, qui est au cœur de mon sujet.

### 3.5. Filtrage des anomalies structurelles (`AveRooms > 10`)

* **Action :** J'ai exclu 213 districts (1,08 %) présentant plus de 10 pièces par ménage en moyenne.
* **Pourquoi :** En segmentant les données par tranches, j'ai observé qu'au-delà de ce seuil, la population s'effondrait brutalement (parfois moins de 50 habitants) tandis que le prix stagnait autour de 160 000 $. Cela prouve qu'il ne s'agit pas de maisons de luxe, mais d'anomalies du recensement (campus universitaires, casernes, hôpitaux). Les garder aurait introduit un biais majeur (effet de levier) faussant le coefficient de la taille.

---

## 4. Bilan du Nettoyage

| Étape                         | Action                                                          | Lignes impactées | Pourcentage       |
| :----------------------------- | :-------------------------------------------------------------- | :---------------- | :---------------- |
| **Dataset initial**      | Chargement brut                                                 | 20 640            | 100 %             |
| **Imputation**           | Remplissage conditionnel de `total_bedrooms`                  | 0                 | 0 %               |
| **Nettoyage Cible**      | Suppression des prix plafonnés à 500 001 $                    | - 965             | - 4,68 %          |
| **Nettoyage Structurel** | Suppression des districts non-résidentiels (`AveRooms > 10`) | - 213             | - 1,08 %          |
| **Dataset Final**        | **Prêt pour l'EDA et la modélisation**                  | **19 462**  | **94,32 %** |

---

## 5. Limites Identifiées et Prochaines Étapes

**Limites :**

* Les données datent de 1990 et ne reflètent pas le marché actuel.
* L'âge médian des logements (`housing_median_age`) reste plafonné à 52 ans (artefact du recensement), ce que je mentionnerai comme limite de mon interprétation.

**Prochaine étape :**
Le dataset étant maintenant propre et cohérent, je passe à l'**Analyse Exploratoire (EDA)**. Je vais produire des visualisations comparatives (Revenu vs Prix et Taille vs Prix) pour confirmer visuellement mes hypothèses avant d'entraîner le modèle de régression linéaire.
