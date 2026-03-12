import os
import sys

# 1. Gestion automatique des chemins (Portabilité Windows/Linux)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(BASE_DIR)

# Construit le chemin vers le CSV (fonctionne partout)
PATH_DATASET = os.path.join(BASE_DIR, "data", "dataset.csv")

from src.services.parser import Parser
from src.services.distance_service import DistanceService
from src.services.output_service import OutputService
from src.algorithms.solomon_solver import SolomonSolver

def main():
    # Vérification si le fichier existe avant de commencer
    if not os.path.exists(PATH_DATASET):
        print(f" ERREUR : Le fichier est introuvable à : {PATH_DATASET}")
        print("Vérifiez que votre fichier s'appelle bien dataset.csv dans le dossier data.")
        return

    parser = Parser()

    print("\n" + " SELECTION DES CLIENTS A LIVRER ".center(40, "="))

    # Demande du nombre de clients
    while True:
        try:
            val = input("Entrer le nombre de clients à livrer (1-100) : ").strip()
            number_of_customers = int(val)
            if 1 <= number_of_customers <= 100:
                break
            print("Erreur : le nombre doit être compris entre 1 et 100.")
        except ValueError:
            print("Erreur : veuillez entrer un nombre entier valide.")

    # Saisie des IDs clients
    selected_customer_ids = []
    print(f"\nVeuillez saisir les {number_of_customers} IDs clients :")
    
    for i in range(number_of_customers):
        while True:
            try:
                c_id = int(input(f" -> Client {i + 1} (ID entre 1 et 100) : "))
                if 1 <= c_id <= 100:
                    if c_id not in selected_customer_ids:
                        selected_customer_ids.append(c_id)
                        break
                    print(" Erreur : ce client a déjà été choisi.")
                else:
                    print(" Erreur : l'ID doit être entre 1 et 100.")
            except ValueError:
                print(" Erreur : veuillez entrer un identifiant entier valide.")

    # 2. Lecture du dataset (Chemin corrigé sans guillemets doubles)
    print(f"\n Lecture des données depuis : {PATH_DATASET}")
    instance = parser.parse(
        PATH_DATASET, 
        vehicle_capacity=200,
        max_vehicles=25,
        selected_customer_ids=selected_customer_ids
    )

    # 3. Construction de la matrice des distances
    DistanceService.build_distance_matrix(instance)

    # Affichage résumé
    print("\n" + " RÉSUMÉ DE L'INSTANCE ".center(40, "-"))
    print(f"Nombre de clients retenus : {len(instance.customers)}")
    print(f"IDs originaux : {[c.id for c in instance.customers]}")

    # 4. Lancement du solveur
    print("\n Calcul de l'itinéraire optimal (Heuristique de Solomon)...")
    solver = SolomonSolver(instance, candidate_k=20)
    solution = solver.solve()

    # 5. Affichage de la solution
    print("\n" + " SOLUTION TROUVÉE ".center(40, "="))
    OutputService.print_solution(solution)

if __name__ == "__main__":
    main()