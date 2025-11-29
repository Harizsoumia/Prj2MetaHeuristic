# -*- coding: utf-8 -*-

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ========================================
# ÉTAPE 1 : CHARGER LES DONNÉES
# ========================================

def load_cities(filename='algeria_20_cities_xy.csv'):
    """
    Charge le fichier CSV contenant les coordonnées des villes
    """
    df = pd.read_csv(filename)
    print(f"✅ {len(df)} villes chargées")
    print(f"Colonnes : {list(df.columns)}")
    return df

# ========================================
# ÉTAPE 2 : CALCULER LA DISTANCE EUCLIDIENNE
# ========================================

def distance_euclidienne(x1, y1, x2, y2):
    """
    Calcule la distance euclidienne entre deux points
    
    Formule : d = √[(x2-x1)² + (y2-y1)²]
    
    Paramètres:
    -----------
    x1, y1 : coordonnées du premier point
    x2, y2 : coordonnées du deuxième point
    
    Retourne:
    ---------
    distance en kilomètres
    """
    return np.sqrt((x2 - x1)**2 + (y2 - y1)**2)

# ========================================
# ÉTAPE 3 : CRÉER LA MATRICE DE DISTANCES
# ========================================

def creer_matrice_distances(df):
    """
    Crée une matrice NxN contenant toutes les distances
    entre chaque paire de villes
    
    Exemple pour 3 villes A, B, C:
    
         A    B    C
    A [  0   50  100 ]
    B [ 50    0   80 ]
    C [100   80    0 ]
    
    Retourne:
    ---------
    matrice : numpy array de dimensions (n_villes, n_villes)
    """
    n = len(df)
    matrice = np.zeros((n, n))
    
    # Parcourir toutes les paires de villes
    for i in range(n):
        for j in range(n):
            if i != j:  # Pas besoin de calculer la distance d'une ville à elle-même
                x1, y1 = df.iloc[i]['x_km'], df.iloc[i]['y_km']
                x2, y2 = df.iloc[j]['x_km'], df.iloc[j]['y_km']
                matrice[i][j] = distance_euclidienne(x1, y1, x2, y2)
    
    print(f"✅ Matrice de distances créée : {matrice.shape}")
    return matrice

# ========================================
# ÉTAPE 4 : CALCULER LA DISTANCE D'UN PARCOURS
# ========================================

def calculer_distance_parcours(parcours, matrice_distances):
    """
    Calcule la distance totale d'un parcours complet
    
    Paramètres:
    -----------
    parcours : liste d'indices des villes dans l'ordre
               Exemple : [0, 3, 1, 2, 0] = Alger → Annaba → Oran → Constantine → Alger
    matrice_distances : matrice des distances entre villes
    
    Retourne:
    ---------
    distance_totale : float (en km)
    """
    distance_totale = 0
    
    # Parcourir le chemin ville par ville
    for i in range(len(parcours) - 1):
        ville_depart = parcours[i]
        ville_arrivee = parcours[i + 1]
        distance_totale += matrice_distances[ville_depart][ville_arrivee]
    
    return distance_totale

# ========================================
# ÉTAPE 5 : FONCTIONS UTILITAIRES
# ========================================

def afficher_distances_alger(df, matrice_distances):
    """
    Affiche les distances d'Alger vers toutes les autres villes
    (Alger est toujours l'indice 0)
    """
    print("\n📍 Distances depuis Alger :")
    print("-" * 40)
    for i in range(1, len(df)):
        ville = df.iloc[i]['city']
        distance = matrice_distances[0][i]
        print(f"  Alger → {ville:20s} : {distance:7.2f} km")

def generer_parcours_aleatoire(n_villes):
    """
    Génère un parcours aléatoire qui commence et finit à Alger (indice 0)
    
    Exemple : [0, 5, 2, 8, 1, 3, 0]
    = Alger → ville5 → ville2 → ville8 → ville1 → ville3 → Alger
    """
    # Toutes les villes sauf Alger
    villes_intermediaires = list(range(1, n_villes))
    
    # Mélanger aléatoirement
    np.random.shuffle(villes_intermediaires)
    
    # Créer le parcours : Alger → villes → Alger
    parcours = [0] + villes_intermediaires + [0]
    
    return parcours

def afficher_parcours(parcours, df, distance):
    """
    Affiche un parcours de manière lisible
    """
    print("\n🗺️  PARCOURS :")
    print("-" * 60)
    for i in range(len(parcours) - 1):
        ville = df.iloc[parcours[i]]['city']
        print(f"  {i+1}. {ville}")
    print(f"\n📏 Distance totale : {distance:.2f} km")
    print("-" * 60)

# ========================================
# ÉTAPE 6 : VISUALISATION
# ========================================

def visualiser_villes(df):
    """
    Dessine les 20 villes sur une carte 2D
    """
    plt.figure(figsize=(12, 8))
    
    # Dessiner toutes les villes
    plt.scatter(df['x_km'], df['y_km'], c='blue', s=100, alpha=0.6, edgecolors='black')
    
    # Mettre les noms des villes
    for i, row in df.iterrows():
        plt.annotate(row['city'], 
                    (row['x_km'], row['y_km']),
                    xytext=(5, 5),
                    textcoords='offset points',
                    fontsize=9,
                    fontweight='bold')
    
    # Mettre Alger en rouge
    alger = df.iloc[0]
    plt.scatter(alger['x_km'], alger['y_km'], c='red', s=200, 
                marker='*', edgecolors='black', linewidths=2, 
                label='Alger (départ)', zorder=5)
    
    plt.xlabel('X (km)', fontsize=12)
    plt.ylabel('Y (km)', fontsize=12)
    plt.title('20 Villes d\'Algérie', fontsize=16, fontweight='bold')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()

def visualiser_parcours(parcours, df, distance):
    """
    Dessine le parcours sur la carte
    """
    plt.figure(figsize=(12, 8))
    
    # Dessiner les villes
    plt.scatter(df['x_km'], df['y_km'], c='blue', s=100, alpha=0.6, edgecolors='black')
    
    # Dessiner le parcours
    for i in range(len(parcours) - 1):
        ville1 = df.iloc[parcours[i]]
        ville2 = df.iloc[parcours[i + 1]]
        plt.plot([ville1['x_km'], ville2['x_km']], 
                [ville1['y_km'], ville2['y_km']], 
                'r-', alpha=0.6, linewidth=2)
    
    # Mettre Alger en rouge
    alger = df.iloc[0]
    plt.scatter(alger['x_km'], alger['y_km'], c='red', s=300, 
                marker='*', edgecolors='black', linewidths=2, zorder=5)
    
    plt.xlabel('X (km)', fontsize=12)
    plt.ylabel('Y (km)', fontsize=12)
    plt.title(f'Parcours TSP - Distance: {distance:.2f} km', fontsize=16, fontweight='bold')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()

# ========================================
# PROGRAMME PRINCIPAL - TEST
# ========================================

if __name__ == "__main__":
    print("="*60)
    print("  PROBLÈME DU VOYAGEUR DE COMMERCE - ALGÉRIE")
    print("="*60)
    
    # 1. Charger les données
    df = load_cities('algeria_20_cities_xy.csv')
    print(f"\n{df.head()}")
    
    # 2. Créer la matrice de distances
    matrice = creer_matrice_distances(df)
    
    # 3. Afficher quelques distances depuis Alger
    afficher_distances_alger(df, matrice)
    
    # 4. Générer un parcours aléatoire
    print("\n" + "="*60)
    print("  TEST : PARCOURS ALÉATOIRE")
    print("="*60)
    
    parcours_test = generer_parcours_aleatoire(len(df))
    distance_test = calculer_distance_parcours(parcours_test, matrice)
    afficher_parcours(parcours_test, df, distance_test)
    
    # 5. Visualiser
    print("\n📊 Génération des graphiques...")
    visualiser_villes(df)
    visualiser_parcours(parcours_test, df, distance_test)
    
    print("\n✅ Tout fonctionne ! Prêt pour les algorithmes !")