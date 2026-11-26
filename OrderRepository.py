"""Where Maple Street Bakery keeps its orders while the program runs. For you to finish.

This file's own name breaks PEP 8 too: see the README, under "The names to fix".
"""


class orderRepository:
    """Keeps every saved order, and finds a customer's orders."""

    def __init__(self):
        self.SavedOrders = []

    def Save(self, newOrder):
        self.SavedOrders.append(newOrder)

    def FindByCustomer(self, customerName):
        return [Order for Order in self.SavedOrders if Order.Customer == customerName]
