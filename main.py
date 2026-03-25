import os
import sys

# 1. GESTION AUTOMATIQUE DES CHEMINS
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.append(BASE_DIR)

# Configuration du fichier de données
FILE_NAME = "dataset_large.csv" 
PATH_DATASET = os.path.join(BASE_DIR, "data", FILE_NAME)

# Imports des modules du projet
from src.services.parser import Parser
from src.services.distance_service import DistanceService
from src.services.output_service import OutputService
from src.algorithms.solomon_solver import SolomonSolver

def main():
    if not os.path.exists(PATH_DATASET):
        print(f"\n[ERREUR] Fichier introuvable : {PATH_DATASET}")
        return

    parser = Parser()
    
    # Premier passage pour analyser le contenu
    temp_instance = parser.parse(PATH_DATASET)
    total_available = len(temp_instance.customers)

    print("\n" + f" CONFIGURATION : {FILE_NAME} ".center(50, "="))
    print(f"Capacité totale du fichier : {total_available} clients disponibles.")

    # --- CHOIX DU MODE D'EXÉCUTION ---
    print("\nChoisissez votre mode de résolution :")
    print("1. Mode Interactif (Choisir le nombre et les IDs des clients)")
    print("2. Mode Automatique (Livrer TOUS les clients du fichier)")
    
    while True:
        choix = input("\nVotre choix (1 ou 2) : ").strip()
        if choix in ['1', '2']:
            break
        print("Erreur : veuillez entrer 1 ou 2.")

    selected_ids = []

    if choix == '1':
        while True:
            try:
                val = input(f"Combien de clients souhaitez-vous livrer (1-{total_available}) : ").strip()
                num_cust = int(val)
                if 1 <= num_cust <= total_available: #verifie si le nombre est compris entre 1 et le nombre total de la dataset#
                    break
                print(f"Erreur : veuillez choisir un nombre entre 1 et {total_available}.")
            except ValueError:
                print("Entrée invalide. Veuillez taper un nombre entier.")

        print(f"\nVeuillez saisir les {num_cust} IDs clients un par un :")
        for i in range(num_cust):
            while True:
                try:
                    c_id = int(input(f" -> ID du client {i + 1} : "))
                    if 1 <= c_id <= total_available:
                        if c_id not in selected_ids:
                            selected_ids.append(c_id)
                            break
                        else:
                            print(" Erreur : cet ID a déjà été saisi.")
                    else:
                        print(f" Erreur : l'ID doit être compris entre 1 et {total_available}.")
                except ValueError:
                    print(" Erreur : veuillez entrer un nombre entier.")
    else:
        print(f"\n[INFO] Mode Automatique : Préparation pour {total_available} clients.")
        selected_ids = [c.id for c in temp_instance.customers]

    # --- ÉTAPE 1 : CHARGEMENT ---
    print(f"\n[1/4] Chargement de {len(selected_ids)} clients...")
    # On passe la capacité de 200 au parser ici
    instance = parser.parse(PATH_DATASET, vehicle_capacity=200, selected_customer_ids=selected_ids)

    # --- ÉTAPE 2 : DISTANCE MATRIX ---
    print("[2/4] Calcul de la matrice des distances euclidiennes...")
    DistanceService.build_distance_matrix(instance)

    # --- ÉTAPE 3 : RÉSOLUTION ---
    print(f"\n[3/4] Exécution de l'heuristique d'insertion (Capacité max : 200)...")
    
    #  On s'assure que la capacité est bien à 200 pour l'instance
    instance.vehicle_capacity = 200 
    
    solver = SolomonSolver(instance)
    solution = solver.solve()

    # --- ÉTAPE 4 : RÉSULTATS ---
    print("[4/4] Génération des graphiques et du rapport...")
    OutputService.plot_solution(instance, solution)
    OutputService.print_solution(solution)

    print("\n" + " FIN DU PROGRAMME ".center(50, "="))

if __name__ == "__main__":
    main()