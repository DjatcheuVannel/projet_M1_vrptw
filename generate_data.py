import pandas as pd
import random
import os

def generate_large_dataset(num_customers=200):
    # 1. Préparation du dossier data
    if not os.path.exists("data"):
        os.makedirs("data")

    data = []
    
    # 2. Création du Dépôt (ID 0)
    # Le dépôt a une fenêtre unique très large (0 à 1500)
    # On met 0 pour les fenêtres 2 et 3 ainsi que pour le service_time du dépôt
    data.append([0, 40, 50, 0, 0, 1500, 0, 0, 0, 0, 0]) 
    
    # 3. Création des clients avec 3 fenêtres de temps
    for i in range(1, num_customers + 1):
        x, y = random.randint(0, 100), random.randint(0, 100)
        demand = random.randint(5, 30)
        
        # MODIFICATION ICI : Temps de service à 2
        service = 2 
        
        # --- Génération de 3 fenêtres chronologiques ---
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
    
    # 4. Noms des colonnes (Structure multi-fenêtres)
    columns = [
        'CUST_NO', 'XCOORD', 'YCOORD', 'DEMAND', 
        'READY_TIME_1', 'DUE_TIME_1', 
        'READY_TIME_2', 'DUE_TIME_2', 
        'READY_TIME_3', 'DUE_TIME_3', 
        'SERVICE_TIME'
    ]
    
    # 5. Création du DataFrame et sauvegarde
    df = pd.DataFrame(data, columns=columns)
    file_path = os.path.join("data", "dataset_large.csv")
    
    df.to_csv(file_path, index=False)
     
    print("-" * 45)
    print(f" SUCCÈS : Fichier généré : {file_path}")
    print(f" SERVICE TIME : Fixé à {service} pour tous les clients")
    print(f" TAILLE : {num_customers} clients + 1 dépôt")
    print("-" * 45)

if __name__ == "__main__":
    generate_large_dataset(200)