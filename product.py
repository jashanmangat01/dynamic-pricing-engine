import random

class Product:
    def __init__(self, product_id, category):
        self.product_id = product_id
        self.category = category
        
        # We assign realistic random numbers based on the category
        if category == "Electronics":
            self.cost_to_produce = round(random.uniform(100.0, 500.0), 2)
            self.competitor_price = round(self.cost_to_produce * random.uniform(1.2, 1.5), 2)
            self.base_demand = random.randint(10, 50)
            self.price_elasticity = round(random.uniform(2.0, 3.5), 2) # High elasticity (people stop buying if it gets expensive)
            
        elif category == "Accessories":
            self.cost_to_produce = round(random.uniform(5.0, 20.0), 2)
            self.competitor_price = round(self.cost_to_produce * random.uniform(2.0, 4.0), 2)
            self.base_demand = random.randint(100, 500)
            self.price_elasticity = round(random.uniform(0.5, 1.2), 2) # Low elasticity (people buy it anyway)

        self.current_price = self.competitor_price # We start by matching the competitor
        
    def __repr__(self):
        # This just makes it look pretty when we print it to the terminal
        return f"ID: {self.product_id} | {self.category} | Cost: ${self.cost_to_produce} | Demand: {self.base_demand}"