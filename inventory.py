class SupplyItem:
    def __init__(self, item_id, name, unit_cost, min_stock, locations):
        self.item_id = item_id
        self.name = name
        self.unit_cost = unit_cost
        self.min_stock = min_stock
        self.locations = locations
