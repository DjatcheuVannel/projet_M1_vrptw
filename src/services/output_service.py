import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch

class OutputService:
    @staticmethod
    def print_solution(solution):
        """Affiche le résumé textuel de la solution dans la console."""
        total_load = sum(route.current_load for route in solution.routes)
        print("\n" + "="*45)
        print("       RAPPORT DE SOLUTION OPTIMISÉE")
        print("="*45)
        print(f"Nombre de véhicules utilisés : {len(solution.routes)}")
        print(f"Distance totale parcourue     : {solution.total_distance():.2f} km")
        print(f"Charge totale livrée          : {total_load:.1f} unités")
        print("-" * 45)

        for index, route in enumerate(solution.routes, start=1):
            ids = [0] + route.get_customer_ids() + [0]
            path_str = " -> ".join(map(str, ids))
            print(f"CAMION {index:02d}")
            print(f"   Trajet : {path_str}")
            print(f"   Charge : {route.current_load:.1f} unités") 
            print(f"   Distance : {route.total_distance:.2f} km")
            print("-" * 45)

    @staticmethod
    def plot_solution(instance, solution):
        """Génère une visualisation individuelle (un graphe par véhicule)."""
        plt.style.use('seaborn-v0_8-whitegrid') 
        cmap = plt.get_cmap('tab10')

        # --- BOUCLE : UN GRAPHE PAR ROUTE ---
        for idx, route in enumerate(solution.routes):
            fig, ax = plt.subplots(figsize=(12, 8))
            color = cmap(idx % 10)
            
            # 1. Préparation des données de la route
            customer_objs = []
            for cid in route.get_customer_ids():
                c_obj = next(c for c in instance.customers if c.id == cid)
                customer_objs.append(c_obj)
            
            full_path = [instance.depot] + customer_objs + [instance.depot]
            
            # 2. Dessin du Dépôt
            ax.scatter(instance.depot.x, instance.depot.y, c='red', edgecolors='white', 
                       marker='s', s=100, label='Dépôt Central', zorder=15)
            
            # 3. Dessin des Clients de cette route
            if customer_objs:
                ax.scatter([c.x for c in customer_objs], [c.y for c in customer_objs], 
                           c=color, s=80, zorder=10, edgecolors='black', linewidth=1, label='Clients')

            # 4. Dessin des flèches et calcul des temps
            current_time = 0
            for i in range(len(full_path) - 1):
                p1, p2 = full_path[i], full_path[i+1]
                
                # Flèche de trajet
                route_arrow = FancyArrowPatch(
                    (p1.x, p1.y), (p2.x, p2.y),
                    connectionstyle="arc3,rad=0.1",
                    arrowstyle='->,head_width=3,head_length=5', 
                    color=color, lw=1.5, alpha=0.8, zorder=4, shrinkB=5
                )
                ax.add_patch(route_arrow)

                # Logique temporelle pour l'affichage
                dist = np.sqrt((p2.x - p1.x)**2 + (p2.y - p1.y)**2)
                arrival_time = current_time + dist

                if p2.id != 0: # Si c'est un client
                    start_service = max(arrival_time, p2.ready_time)
                    dep_time = start_service + p2.service_time
                    
                    txt = f"ID:{p2.id}\nArr:{arrival_time:.1f}\nDep:{dep_time:.1f}"
                    ax.annotate(txt, (p2.x, p2.y), xytext=(10, 10), textcoords='offset points', 
                                fontsize=8, fontweight='bold',
                                bbox=dict(boxstyle='round,pad=0.2', fc='white', ec=color, alpha=0.9),
                                zorder=11)
                    current_time = dep_time
                else: # Retour au dépôt
                    ax.annotate(f"RETOUR\nHeure: {arrival_time:.1f}", (p2.x, p2.y), 
                                xytext=(-30, -30), textcoords='offset points', 
                                color='black', fontweight='bold', fontsize=9,
                                arrowprops=dict(arrowstyle='->', color='gray'))

            # 5. Habillage du graphe spécifique au véhicule
            ax.set_title(f"TOURNÉE DU VÉHICULE n°{idx+1}\nCharge : {route.current_load:.1f} u | Distance : {route.total_distance:.2f} km", 
                         fontsize=14, fontweight='bold', color=color)
            ax.set_xlabel("Coordonnée X"); ax.set_ylabel("Coordonnée Y")
            ax.legend(loc='upper right')
            
            # Ajustement des limites pour zoomer sur la tournée
            all_x = [p.x for p in full_path]
            all_y = [p.y for p in full_path]
            ax.set_xlim(min(all_x)-5, max(all_x)+5)
            ax.set_ylim(min(all_y)-5, max(all_y)+5)

            plt.tight_layout()
            
        # Affichage de toutes les fenêtres à la fin
        plt.show()