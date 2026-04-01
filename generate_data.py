import pandas as pd
import random
import os

def generate_large_dataset(num_customers=200):
    # 1. Vérification de l'espace disque avant de commencer (Optionnel mais conseillé)
    if not os.path.exists("data"):
        os.makedirs("data")

    data = []
    
    # 2. Création du Dépôt (ID 0) 
    # ATTENTION : On doit mettre des valeurs pour TOUTES les colonnes
    # x=40, y=50, demand=0, r1=0, d1=1500, r2=0, d2=1500, r3=0, d3=1500, service=0
    data.append([0, 40, 50, 0, 0, 1500, 0, 1500, 0, 1500, 0]) 
    
    # 3. Création des clients
    for i in range(1, num_customers + 1):
        x, y = random.randint(0, 100), random.randint(0, 100)
        demand = random.randint(5, 30)
        service = 2 
        
        # Fenêtre 1 (Matin)
        r1 = random.randint(0, 100)
        d1 = r1 + random.randint(40, 80)
        # Fenêtre 2 (Après-midi)
        r2 = d1 + random.randint(30, 60) 
        d2 = r2 + random.randint(40, 80)
        # Fenêtre 3 (Soir)
        r3 = d2 + random.randint(30, 60)
        d3 = r3 + random.randint(40, 80)
        
        data.append([i, x, y, demand, r1, d1, r2, d2, r3, d3, service])
    
    columns = [
        'CUST_NO', 'XCOORD', 'YCOORD', 'DEMAND', 
        'READY_TIME_1', 'DUE_TIME_1', 
        'READY_TIME_2', 'DUE_TIME_2', 
        'READY_TIME_3', 'DUE_TIME_3', 
        'SERVICE_TIME'
    ]
    
    df = pd.DataFrame(data, columns=columns)
    file_path = os.path.join("data", "dataset_large.csv")
    
    # --- GESTION DE L'ERREUR DISQUE PLEIN ---
    try:
        df.to_csv(file_path, index=False)
        print("-" * 45)
        print(f" SUCCÈS : Fichier généré : {file_path}")
        print("-" * 45)
    except OSError as e:
        print("\n [ERREUR CRITIQUE] Impossible d'écrire le fichier.")
        print("Cause probable : Ton disque dur est plein (Errno 28).")
        print("Action : Vide la corbeille ou supprime des fichiers inutiles.")

if __name__ == "__main__":
    generate_large_dataset(200)