import networkx as nx
import matplotlib.pyplot as plt

# --- PARTIE 1 : RESPONSABLE DONNÉES ---

# Création du graphe
G = nx.Graph()

# Ajout des influenceurs (Noeuds)
influenceurs = [
    "Elon Musk", "Bill Gates", "Mark Zuckerberg", "Jeff Bezos", "Tim Cook",
    "Sam Altman", "Jensen Huang", "Satya Nadella", "Vitalik Buterin", "Jack Dorsey",
    "Yann LeCun", "Andrew Ng", "Demis Hassabis", "MrBeast", "Marques Brownlee",
    "Lex Fridman", "Joe Rogan", "Paul Graham", "Naval Ravikant", "Cathie Wood"
]
G.add_nodes_from(influenceurs)

# Ajout des relations (Arêtes)
liens = [
    ("Elon Musk", "Jack Dorsey"), ("Elon Musk", "Sam Altman"), ("Elon Musk", "Lex Fridman"),
    ("Bill Gates", "Satya Nadella"), ("Sam Altman", "Satya Nadella"), ("Yann LeCun", "Andrew Ng"),
    ("Marques Brownlee", "MrBeast"), ("Lex Fridman", "Joe Rogan"), ("Naval Ravikant", "Paul Graham")
    # Vous pouvez ajouter d'autres liens ici pour atteindre 30-40 liens
]
G.add_edges_from(liens)

# Calcul de la densité pour le rapport
densite = nx.density(G)
print(f"Nombre de nœuds : {G.number_of_nodes()}")
print(f"Nombre de liens : {G.number_of_edges()}")
print(f"Densité du réseau : {densite:.4f}")
# --- PARTIE 2 : ANALYSTE DE PROXIMITÉ ---

# 1. Calcul de la Centralité de Degré (Popularité directe)
# Cette mesure compte simplement le nombre de connexions de chaque influenceur.
centralite_degre = nx.degree_centrality(G)

# 2. Calcul de la Centralité de Proximité (Efficacité de diffusion)
# Cette mesure calcule qui est le plus "proche" de tous les autres en moyenne.
centralite_proximite = nx.closeness_centrality(G)

# --- AFFICHAGE DES RÉSULTATS ---

print("\n--- CLASSEMENT PAR DEGRÉ (Les plus connectés) ---")
top_degre = sorted(centralite_degre.items(), key=lambda x: x[1], reverse=True)[:5]
for nom, score in top_degre:
    print(f"{nom}: {score:.3f}")

print("\n--- CLASSEMENT PAR PROXIMITÉ (Les plus centraux) ---")
top_proximite = sorted(centralite_proximite.items(), key=lambda x: x[1], reverse=True)[:5]
for nom, score in top_proximite:
    print(f"{nom}: {score:.3f}")