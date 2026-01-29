import networkx as nx
import matplotlib.pyplot as plt

# --- 1. CONSTRUCTION DU GRAPHE (Données existantes) ---
G = nx.Graph()

# Liste des influenceurs (Nœuds)
influenceurs = [
    "Elon Musk", "Bill Gates", "Mark Zuckerberg", "Jeff Bezos", "Tim Cook",
    "Sam Altman", "Jensen Huang", "Satya Nadella", "Vitalik Buterin", "Jack Dorsey",
    "Yann LeCun", "Andrew Ng", "Demis Hassabis", "MrBeast", "Marques Brownlee",
    "Lex Fridman", "Joe Rogan", "Paul Graham", "Naval Ravikant", "Cathie Wood"
]
G.add_nodes_from(influenceurs)

# Liste des connexions (Arêtes) - Copié de votre fichier
liens = [
    ("Elon Musk", "Jack Dorsey"), ("Elon Musk", "Sam Altman"), ("Elon Musk", "Lex Fridman"),
    ("Bill Gates", "Satya Nadella"), ("Sam Altman", "Satya Nadella"), ("Yann LeCun", "Andrew Ng"),
    ("Marques Brownlee", "MrBeast"), ("Lex Fridman", "Joe Rogan"), ("Naval Ravikant", "Paul Graham")
]
G.add_edges_from(liens)

# --- AJOUT TÂCHE 3 : CALCUL DES MÉTRIQUES MANQUANTES ---
# Calcul du PageRank (pour la TAILLE des bulles)
pagerank_scores = nx.pagerank(G)

# Calcul de l'Intermédiarité (pour la COULEUR des bulles)
betweenness_scores = nx.betweenness_centrality(G)

print("Calculs terminés : PageRank et Intermédiarité prêts.")


# --- 2. PRÉPARATION DU STYLE VISUEL ---

# Définition des tailles de nœuds
# On multiplie le score PageRank par 5000 pour que les bulles soient visibles
node_sizes = [pagerank_scores[node] * 5000 for node in G.nodes()]

# Définition des couleurs de nœuds
# On crée une liste de scores d'intermédiarité qui servira pour la "Heatmap"
node_colors = [betweenness_scores[node] for node in G.nodes()]

print("Styles visuels (Tailles et Couleurs) configurés.")


# --- 3. CALCUL DE LA DISPOSITION (LAYOUT) ---

# Utilisation de l'algorithme "spring" (ressort) qui écarte les nœuds naturellement
# seed=42 permet d'avoir toujours le même dessin (utile pour le rapport)
pos = nx.spring_layout(G, seed=42, k=0.3)  

print("Positions calculées.")

# --- 4. DESSIN ET AFFICHAGE FINAL ---

plt.figure(figsize=(12, 10))  # Taille de l'image

# Dessiner les Nœuds (Bulles)
nodes = nx.draw_networkx_nodes(G, pos, 
                       node_size=node_sizes, 
                       node_color=node_colors, 
                       cmap=plt.cm.plasma,  # Palette de couleurs (Violet -> Jaune)
                       alpha=0.9)

# Dessiner les Arêtes (Liens)
nx.draw_networkx_edges(G, pos, alpha=0.3, edge_color="gray")

# Dessiner les Étiquettes (Noms)
nx.draw_networkx_labels(G, pos, font_size=10, font_weight="bold", verticalalignment="bottom")

# Ajouter une barre de couleur (Légende pour l'Intermédiarité)
plt.colorbar(nodes, label="Score Intermédiarité (Influence 'Pont')")

# Titre et suppression des axes
plt.title("Cartographie de l'Influence Tech (Taille=PageRank, Couleur=Ponts)", fontsize=15)
plt.axis("off")

# Afficher le résultat
plt.show()