import networkx as nx
import matplotlib.pyplot as plt
import csv
import os

# =============================================================================
# 1. CHARGEMENT DES DONNÉES DU GROUPE (Elon Musk, Bill Gates...)
# =============================================================================

def creer_graphe_projet():
    """
    Reconstitution exacte du graphe du projet (données de analysereseau.py).
    """
    print("🌍 CHARGEMENT : Importation du réseau 'Influenceurs Tech'...")
    G = nx.Graph()

    # Liste des influenceurs (Copie exacte de ton fichier groupe)
    influenceurs = [
        "Elon Musk", "Bill Gates", "Mark Zuckerberg", "Jeff Bezos", "Tim Cook",
        "Sam Altman", "Jensen Huang", "Satya Nadella", "Vitalik Buterin", "Jack Dorsey",
        "Yann LeCun", "Andrew Ng", "Demis Hassabis", "MrBeast", "Marques Brownlee",
        "Lex Fridman", "Joe Rogan", "Paul Graham", "Naval Ravikant", "Cathie Wood"
    ]
    G.add_nodes_from(influenceurs)

    # Liste des liens (Copie exacte de ton fichier groupe)
    liens = [
        ("Elon Musk", "Jack Dorsey"), ("Elon Musk", "Sam Altman"), ("Elon Musk", "Lex Fridman"),
        ("Bill Gates", "Satya Nadella"), ("Sam Altman", "Satya Nadella"), ("Yann LeCun", "Andrew Ng"),
        ("Marques Brownlee", "MrBeast"), ("Lex Fridman", "Joe Rogan"), ("Naval Ravikant", "Paul Graham")
    ]
    G.add_edges_from(liens)
    
    return G

# =============================================================================
# 2. FONCTIONS D'EXPORT ET VISUALISATION (Ton code Pro)
# =============================================================================

def sauvegarder_resultats_csv(data_betweenness, data_pagerank, filename="rapport_analyse_metriques.csv"):
    try:
        with open(filename, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(["Rang", "Profil_Pont (Betweenness)", "Score_Pont", "Profil_Influent (PageRank)", "Score_PageRank"])
            limit = min(10, len(data_betweenness))
            for i in range(limit):
                nom_b, score_b = data_betweenness[i]
                nom_p, score_p = data_pagerank[i]
                writer.writerow([i+1, nom_b, f"{score_b:.4f}", nom_p, f"{score_p:.4f}"])
        print(f"💾 Export réussi : '{filename}' généré avec les VRAIS noms.")
    except Exception as e:
        print(f"❌ Erreur CSV : {e}")

def visualiser_influence(G, betweenness, pagerank):
    plt.figure(figsize=(14, 12)) # Plus grand pour lire les noms
    
    # Tailles et Couleurs
    node_sizes = [pagerank.get(node, 0) * 8000 for node in G.nodes()] # x8000 car PageRank petit
    node_colors = [betweenness.get(node, 0) for node in G.nodes()]
    
    pos = nx.spring_layout(G, seed=42, k=0.3) # k=0.3 écarte plus les nœuds
    
    # Dessin
    nodes = nx.draw_networkx_nodes(G, pos, node_size=node_sizes, node_color=node_colors, cmap=plt.cm.plasma, alpha=0.9)
    nx.draw_networkx_edges(G, pos, alpha=0.3, edge_color='gray')
    
    # Étiquettes (Noms décalés pour ne pas être cachés par les points)
    nx.draw_networkx_labels(G, pos, font_size=9, font_weight='bold', verticalalignment="bottom")
    
    plt.colorbar(nodes, label="Score Intermédiarité (Ponts)")
    plt.title("Cartographie : Qui sont les vrais leaders Tech ?", fontsize=16)
    plt.axis('off')
    
    filename = "visuel_influence_tech.png"
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    print(f"🖼️  Image générée : '{filename}'")
    plt.show()

# =============================================================================
# 3. EXÉCUTION
# =============================================================================

def executer_analyse_strategique(G):
    print("\n" + "#" * 60)
    print(">>> ANALYSE D'INFLUENCE SUR LE RÉSEAU RÉEL")
    print("#" * 60)

    # Calculs
    betweenness = nx.betweenness_centrality(G, normalized=True)
    top_betweenness = sorted(betweenness.items(), key=lambda x: x[1], reverse=True)

    try:
        pagerank = nx.pagerank(G, alpha=0.85)
    except:
        pagerank = {n: 0 for n in G.nodes()}
    top_pagerank = sorted(pagerank.items(), key=lambda x: x[1], reverse=True)

    # Affichage
    print("\n--- 🏆 LES PONTS (Ceux qui connectent les groupes) ---")
    for i, (n, s) in enumerate(top_betweenness[:3], 1):
        print(f"{i}. {n} ({s:.4f})")

    print("\n--- 💎 LES INFLUENTS (PageRank) ---")
    for i, (n, s) in enumerate(top_pagerank[:3], 1):
        print(f"{i}. {n} ({s:.4f})")
    
    sauvegarder_resultats_csv(top_betweenness, top_pagerank)
    visualiser_influence(G, betweenness, pagerank)

if __name__ == "__main__":
    # On utilise maintenant la fonction PROJET, plus la démo
    G = creer_graphe_projet()
    executer_analyse_strategique(G)