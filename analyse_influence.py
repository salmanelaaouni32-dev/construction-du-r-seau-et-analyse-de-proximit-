import networkx as nx
import matplotlib.pyplot as plt
import csv
import os

# =============================================================================
# UTILITAIRES : GESTION DONNÉES ET MODE DÉMO
# =============================================================================

def creer_graphe_demo():
    """
    Génère un graphe par défaut (Karate Club) pour permettre l'exécution 
    autonome du script sans dépendance externe.
    """
    print("⚠️  MODE DÉMO ACTIVÉ : Utilisation du dataset 'Karate Club'.")
    G_demo = nx.karate_club_graph()
    G_demo.add_edge(0, 33) # Renforcement artificiel pour la démonstration
    return G_demo

def sauvegarder_resultats_csv(data_betweenness, data_pagerank, filename="rapport_analyse_metriques.csv"):
    """
    Exporte les résultats calculés dans un fichier CSV structuré.
    Colonnes : Rang, Nom (Intermédiarité), Score, Nom (PageRank), Score.
    """
    try:
        with open(filename, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            # En-têtes du fichier CSV
            writer.writerow(["Rang", "Profil_Pont (Betweenness)", "Score_Pont", "Profil_Influent (PageRank)", "Score_PageRank"])
            
            limit = min(10, len(data_betweenness))
            
            for i in range(limit):
                nom_b, score_b = data_betweenness[i]
                nom_p, score_p = data_pagerank[i]
                # Formatage des scores à 4 décimales pour la précision
                writer.writerow([i+1, nom_b, f"{score_b:.4f}", nom_p, f"{score_p:.4f}"])
                
        print(f"💾 Export réussi : '{filename}' généré.")
    except Exception as e:
        print(f"❌ Erreur critique lors de l'export CSV : {e}")

# =============================================================================
# MODULE DE VISUALISATION AVANCÉE
# =============================================================================

def visualiser_influence(G, betweenness, pagerank):
    """
    Génère une cartographie visuelle du réseau.
    - La taille des nœuds dépend du score PageRank (Influence).
    - La couleur des nœuds dépend du score Betweenness (Contrôle du flux).
    """
    plt.figure(figsize=(12, 10))
    
    # Normalisation des tailles pour l'affichage graphique
    node_sizes = [pagerank.get(node, 0) * 5000 for node in G.nodes()]
    
    # Mapping des couleurs selon l'intermédiarité
    node_colors = [betweenness.get(node, 0) for node in G.nodes()]
    
    # Algorithme de spatialisation (Spring Layout) pour écarter les nœuds
    pos = nx.spring_layout(G, seed=42, k=0.15)
    
    # Rendu graphique
    nodes = nx.draw_networkx_nodes(G, pos, 
                                   node_size=node_sizes, 
                                   node_color=node_colors, 
                                   cmap=plt.cm.plasma, 
                                   alpha=0.9)
    
    nx.draw_networkx_edges(G, pos, alpha=0.3, edge_color='gray')
    nx.draw_networkx_labels(G, pos, font_size=8, font_weight='bold')
    
    plt.colorbar(nodes, label="Indice de Centralité d'Intermédiarité")
    plt.title("Analyse Topologique : Influence & Points de Contrôle", fontsize=14)
    plt.axis('off')
    
    filename = "visualisation_reseau_analyse.png"
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    print(f"🖼️  Visualisation générée : '{filename}'")
    plt.show()

# =============================================================================
# LOGIQUE PRINCIPALE D'ANALYSE
# =============================================================================

def executer_analyse_strategique(G):
    """
    Fonction maîtresse qui orchestre le calcul des métriques et la génération des rapports.
    Retourne les dictionnaires de résultats pour une utilisation ultérieure.
    """
    print("\n" + "#" * 60)
    print(">>> DÉMARRAGE DU MODULE D'ANALYSE STRATÉGIQUE")
    print("#" * 60)

    # 1. Calcul de la Centralité d'Intermédiarité (Betweenness)
    # Identifie les nœuds qui relient les communautés entre elles.
    print("1️⃣  Calcul des indicateurs de flux (Betweenness)...")
    betweenness = nx.betweenness_centrality(G, normalized=True)
    top_betweenness = sorted(betweenness.items(), key=lambda x: x[1], reverse=True)

    # 2. Calcul du PageRank (Algorithme de réputation)
    # Identifie les nœuds disposant d'une influence qualitative.
    print("2️⃣  Calcul des indicateurs de réputation (PageRank)...")
    try:
        pagerank = nx.pagerank(G, alpha=0.85)
    except:
        # Fallback en cas de non-convergence sur certains graphes complexes
        pagerank = {n: 0 for n in G.nodes()}
    top_pagerank = sorted(pagerank.items(), key=lambda x: x[1], reverse=True)

    # 3. Affichage console synthétique
    print("\n--- 🏆 TOP 3 : PASSEURS D'INFORMATION (PONTS) ---")
    for i, (n, s) in enumerate(top_betweenness[:3], 1):
        print(f"{i}. {n} (Score: {s:.4f})")

    print("\n--- 💎 TOP 3 : LEADERS D'OPINION (PAGERANK) ---")
    for i, (n, s) in enumerate(top_pagerank[:3], 1):
        print(f"{i}. {n} (Score: {s:.4f})")
    
    # 4. Sauvegarde des données
    sauvegarder_resultats_csv(top_betweenness, top_pagerank)

    # 5. Génération du graphique
    print("\n3️⃣  Génération de la matrice visuelle...")
    visualiser_influence(G, betweenness, pagerank)

    return top_betweenness, top_pagerank

# =============================================================================
# POINT D'ENTRÉE (EXECUTION AUTONOME)
# =============================================================================

if __name__ == "__main__":
    # Vérification de l'environnement : Si 'G' n'existe pas, on charge la démo.
    if 'G' not in locals():
        G = creer_graphe_demo()
    
    executer_analyse_strategique(G)