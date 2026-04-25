def calculate_expected_profit(price, product):
    # 1. Calculate how many we expect to sell at this price
    expected_demand = product.base_demand - (product.price_elasticity * price)
    
    # You can't sell negative items
    if expected_demand < 0:
        expected_demand = 0
        
    # 2. Profit = Margin (Price - Cost) * Volume
    margin = price - product.cost_to_produce
    expected_profit = margin * expected_demand
    
    return expected_profit

def find_optimal_price(product):
    # The absolute lowest we can charge is what it costs to make
    low = product.cost_to_produce 
    
    # Let's say the absolute maximum we could ever charge is triple the competitor price
    high = product.competitor_price * 3.0 
    
    # Ternary Search loop to find the peak of the profit curve
    for _ in range(100): # 100 iterations is mathematically enough to find the exact penny
        m1 = low + (high - low) / 3
        m2 = high - (high - low) / 3
        
        profit1 = calculate_expected_profit(m1, product)
        profit2 = calculate_expected_profit(m2, product)
        
        # Move our search window towards the higher profit
        if profit1 < profit2:
            low = m1
        else:
            high = m2
            
    # The optimal price is dead in the center of our final tiny window
    optimal_price = (low + high) / 2
    max_profit = calculate_expected_profit(optimal_price, product)
    
    return round(optimal_price, 2), round(max_profit, 2)