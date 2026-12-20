# Tâche 4 — Visualisation du réseau d’influence tech

**Akram Belhaj** · Structures de données avancées et théorie des graphes · Janvier 2026

[Code source](https://github.com/salmanelaaouni32-dev/construction-du-r-seau-et-analyse-de-proximit-/blob/tache-4-visualisation/visualisation_complete.py) · [Branche de la tâche 4](https://github.com/salmanelaaouni32-dev/construction-du-r-seau-et-analyse-de-proximit-/tree/tache-4-visualisation) · [Commit de contribution](https://github.com/salmanelaaouni32-dev/construction-du-r-seau-et-analyse-de-proximit-/commit/5efe6153f1ac6d0fe242f2de94b0dbfdda7f3d7c)

**Un profil bien classé par PageRank sert-il aussi de relais entre les autres profils ?** Pour répondre à cette question, j’ai développé `visualisation_complete.py`. Le script représente sur une même carte l’importance relative de chaque profil et son rôle dans les chemins qui relient les autres membres du réseau.

## Ma contribution

J’ai repris le graphe non orienté du groupe, composé de **20 profils et 9 liens**, et intégré le calcul des deux indicateurs dans un script autonome. NetworkX calcule les scores et positionne les nœuds. Matplotlib dessine les liens, les profils et leurs noms, puis ajoute une barre de couleur pour lire les valeurs d’intermédiarité.

| Élément de la carte | Comment le lire |
| --- | --- |
| Aire du nœud | Plus le PageRank est élevé, plus le disque est grand. Le script multiplie le score par 5 000 pour obtenir une taille lisible. |
| Couleur du nœud | La palette `plasma` va du violet foncé au jaune. Les tons clairs signalent les profils qui se trouvent sur de nombreux plus courts chemins entre d’autres profils. |
| Trait gris | Chaque trait indique une relation directe entre deux profils. Les liens sont sans orientation et de même poids. |

La disposition `spring_layout(G, seed=42, k=0.3)` fixe l’initialisation du placement pour reproduire la figure dans le même environnement. La distance à l’écran ne mesure pas la proximité dans le graphe.

## Lecture des résultats

Le groupe principal rassemble **7 profils**. Ce schéma reprend ses six liens et les couleurs d’intermédiarité de la carte. Les étiquettes ont ici une taille uniforme pour faciliter la lecture.

```mermaid
flowchart TB
    EM["Elon Musk"] --- JD["Jack Dorsey"]
    EM --- SA["Sam Altman"]
    EM --- LF["Lex Fridman"]
    SA --- SN["Satya Nadella"]
    SN --- BG["Bill Gates"]
    LF --- JR["Joe Rogan"]
    classDef high fill:#f0f921,color:#111827,stroke:#92990e
    classDef medium fill:#f68d45,color:#111827,stroke:#b45309
    classDef low fill:#c03a83,color:#ffffff,stroke:#922865
    classDef zero fill:#0d0887,color:#ffffff,stroke:#4842b9
    class EM high
    class SA medium
    class SN,LF low
    class JD,BG,JR zero
```

Les quatre profils dont l’intermédiarité est positive sont classés ci-dessous par PageRank décroissant. Les scores sont arrondis à quatre décimales.

| Profil | PageRank | Intermédiarité normalisée |
| --- | ---: | ---: |
| **Elon Musk** | **0,1167** | **0,0643** |
| Satya Nadella | 0,0837 | 0,0292 |
| Lex Fridman | 0,0827 | 0,0292 |
| Sam Altman | 0,0793 | 0,0468 |

**Elon Musk arrive en tête des deux classements.** Il relie trois branches du groupe principal. Par exemple, le seul chemin entre Jack Dorsey et Joe Rogan passe par Elon Musk puis Lex Fridman.

**Sam Altman illustre l’intérêt de combiner les deux mesures.** Son disque est légèrement plus petit que celui de Satya Nadella, mais sa couleur est plus claire. Il arrive quatrième au PageRank et deuxième en intermédiarité. Tous les chemins qui relient Bill Gates ou Satya Nadella au reste du groupe passent par lui.

Les 13 autres profils forment trois paires et sept nœuds isolés. Ces résultats décrivent uniquement les neuf relations saisies dans le script. Ils ne permettent pas de déduire l’influence réelle de ces personnalités.

## Reproduire la visualisation

Git et Python 3 sont nécessaires. Les données sont définies dans le script, qui fonctionne sans fichier CSV ni accès à une API.

### 1. Récupérer la branche et créer un environnement Python

```bash
git clone --branch tache-4-visualisation --single-branch https://github.com/salmanelaaouni32-dev/construction-du-r-seau-et-analyse-de-proximit-.git reseau-tech
cd reseau-tech
python3 -m venv .venv
source .venv/bin/activate
```

Sous Windows avec PowerShell, remplacer les deux dernières commandes par `py -m venv .venv` puis `.\.venv\Scripts\Activate.ps1`.

### 2. Installer les bibliothèques et lancer le script

```bash
python -m pip install networkx matplotlib scipy
python visualisation_complete.py
```

Une fenêtre Matplotlib affiche les 20 profils, les 9 liens et l’échelle d’intermédiarité. Le script utilise `plt.show()` sans enregistrer de fichier. Pour exporter la carte en PNG, ajouter cette ligne juste avant `plt.show()` dans `visualisation_complete.py`.

```python
plt.savefig("reseau_tech.png", dpi=300, bbox_inches="tight")
```

En cas de chevauchement des noms, agrandir la fenêtre ou utiliser le zoom de Matplotlib pour examiner le groupe principal.

> **Vérification des scores**  
> Le [rapport CSV du groupe](https://github.com/salmanelaaouni32-dev/construction-du-r-seau-et-analyse-de-proximit-/blob/tache-4-visualisation/rapport_analyse_metriques.csv) présente deux classements indépendants. Pour comparer les deux scores d’une personne, rechercher son nom dans chaque classement. Une même ligne peut désigner deux profils différents.
