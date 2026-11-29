class SupplyItem:
    def __init__(self, item_id, name, unit_cost, min_stock, locations):
        self.item_id = item_id
        self.name = name
        self.unit_cost = unit_cost
        self.min_stock = min_stock
        self.locations = locations

    def total_stock(self):
        return sum(self.locations.values())

    def is_stock_below_min(self):
        return self.total_stock() < self.min_stock
