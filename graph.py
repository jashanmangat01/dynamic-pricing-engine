from collections import deque

class MarketGraph:
    def __init__(self):
        # This dictionary is our Adjacency List
        # Format: { 'PROD_001': [('PROD_002', 0.5), ('PROD_003', 0.2)] }
        self.adj_list = {}

    def add_product(self, product_id):
        if product_id not in self.adj_list:
            self.adj_list[product_id] = []

    def add_relationship(self, source_id, target_id, weight):
        # Weight means: If source sales jump by 10%, target sales jump by (10% * weight)
        self.add_product(source_id)
        self.add_product(target_id)
        self.adj_list[source_id].append((target_id, weight))

    def trigger_ripple_effect(self, catalog_dict, start_id, initial_demand_change_pct):
        # We use a Queue for Breadth-First Search (BFS)
        queue = deque([(start_id, initial_demand_change_pct)])
        visited = set([start_id])

        print(f"\n🌊 RIPPLE EFFECT TRIGGERED BY {start_id} 🌊")
        print("-" * 50)

        while queue:
            curr_id, demand_change = queue.popleft()

            # Check all connected products
            for neighbor_id, weight in self.adj_list.get(curr_id, []):
                if neighbor_id not in visited:
                    visited.add(neighbor_id)
                    
                    # Calculate how much the neighbor's demand changes
                    neighbor_change = demand_change * weight
                    
                    # Grab the actual product object and update its demand
                    neighbor_product = catalog_dict[neighbor_id]
                    old_demand = neighbor_product.base_demand
                    
                    # Apply the change
                    neighbor_product.base_demand = int(old_demand * (1 + neighbor_change))
                    
                    print(f" -> {neighbor_id} ({neighbor_product.category}) demand changed by {neighbor_change*100:.1f}%.")
                    print(f"    New Base Demand: {old_demand} ➔ {neighbor_product.base_demand}")
                    
                    # Add neighbor to queue to see if the ripple continues!
                    queue.append((neighbor_id, neighbor_change))
        print("-" * 50 + "\n")