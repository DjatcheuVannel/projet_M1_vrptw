import csv
from src.models.customer import Customer
from src.models.depot import Depot
from src.models.instance import VRPTWInstance

class Parser:
    # Cette classe lit le fichier CSV et construit les objets du problème
    def parse(self, file_path, vehicle_capacity=200, max_vehicles=25, selected_customer_ids=None):
        depot = None
        customers = []

        with open(file_path, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                cust_id = int(row["CUST_NO"])
                x = float(row["XCOORD"])
                y = float(row["YCOORD"])
                demand = float(row["DEMAND"])
                service_time = 2 # Tu peux mettre float(row["SERVICE_TIME"]) si présent

                # --- LOGIQUE DE SÉLECTION DE LA MEILLEURE FENÊTRE ---
                
                # On initialise avec la fenêtre 1 (par défaut)
                best_ready = float(row["READY_TIME_1"])
                best_due = float(row["DUE_TIME_1"])
                max_width = best_due - best_ready

                # On vérifie si les fenêtres 2 et 3 existent dans le fichier
                for i in range(2, 4):
                    r_key = f"READY_TIME_{i}"
                    d_key = f"DUE_TIME_{i}"
                    
                    if r_key in row and d_key in row:
                        r_curr = float(row[r_key])
                        d_curr = float(row[d_key])
                        width = d_curr - r_curr
                        
                        # Si cette fenêtre est plus large, on la choisit
                        if width > max_width:
                            max_width = width
                            best_ready = r_curr
                            best_due = d_curr

                

                if cust_id == 0:
                    # Le dépôt garde sa fenêtre principale (souvent la plus large de toute façon)
                    depot = Depot(
                        x=x,
                        y=y,
                        ready_time=best_ready,
                        due_time=best_due
                    )
                else:
                    customer = Customer(
                        customer_id=cust_id,
                        x=x,
                        y=y,
                        demand=demand,
                        ready_time=best_ready,
                        due_time=best_due,
                        service_time=service_time
                    )
                    customers.append(customer)

        if depot is None:
            raise ValueError("Aucun dépôt trouvé dans le CSV. Il faut une ligne avec CUST_NO = 0.")

        # Si l'utilisateur a choisi certains clients, on filtre
        if selected_customer_ids is not None:
            customers = [c for c in customers if c.id in selected_customer_ids]

        instance = VRPTWInstance(
            depot=depot,
            customers=customers,
            vehicle_capacity=vehicle_capacity,
            max_vehicles=max_vehicles
        )

        return instance