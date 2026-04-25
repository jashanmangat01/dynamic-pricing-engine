import random
import heapq
from product import Product
from graph import MarketGraph
from optimizer import find_optimal_price, calculate_expected_profit

def generate_catalog(num_items):
    catalog = []
    categories = ["Electronics", "Accessories"]
    for i in range(num_items):
        cat = random.choice(categories)
        prod_id = f"PROD_{str(i).zfill(4)}" 
        catalog.append(Product(prod_id, cat))
    return catalog

# --- MAIN EXECUTION ---
if __name__ == "__main__":
    # 1. Generate Catalog and create a Dictionary for O(1) lightning-fast lookups
    my_store_list = generate_catalog(1000)
    catalog_dict = {item.product_id: item for item in my_store_list}

    # 2. Initialize our Market Graph
    market = MarketGraph()

    # Let's force our first 3 items to be specific things for this test
    catalog_dict['PROD_0000'].category = "Electronics (Gaming Console)"
    catalog_dict['PROD_0001'].category = "Accessories (Controller)"
    catalog_dict['PROD_0002'].category = "Accessories (Batteries)"

    # 3. Create the Dependencies (The Graph Edges)
    # Console -> Controller (Weight 0.6: Very strong link)
    market.add_relationship('PROD_0000', 'PROD_0001', 0.6)
    
    # Controller -> Batteries (Weight 0.3: Moderate link)
    market.add_relationship('PROD_0001', 'PROD_0002', 0.3)

    print("System Initialized. Market relationships mapped.")

    # 4. Simulate a massive price drop on the Gaming Console
    print("\n[ACTION] Executive decision: Dropping the price of PROD_0000 by 50%!")
    
    # Let's say this price drop causes a 40% (0.40) increase in Console sales
    console_sales_jump = 0.40 
    
    # 5. Trigger the BFS Ripple Effect
    market.trigger_ripple_effect(catalog_dict, 'PROD_0000', console_sales_jump)

    print("Success! The system automatically updated the demand for all dependent products using Breadth-First Search.")