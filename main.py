class Order:
    def __init__(self, price, quantity):
        self.price = price
        self.quantity = quantity

    def calculate_for_regular(self):
        return self._calculate_base_total()

    def calculate_for_vip(self):
        total = self._calculate_base_total()
        return total * 0.8

    def _calculate_base_total(self):
        total = self.price * self.quantity
        if self.quantity > 10:
            total = total * 0.9
        return total