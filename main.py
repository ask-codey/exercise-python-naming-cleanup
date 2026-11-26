"""Runs Maple Street Bakery's orders for one morning and prints what happened.

Ready to use, except for the names: when you rename something in orders.py or OrderRepository.py, this file has to
use the new name too. Rename (F2 in VS Code) changes it here for you. A file's new name you change by hand, in its
import line and everywhere this file uses it.
"""

import OrderRepository
import orders

repository = OrderRepository.orderRepository()

maya = orders.Order("Maya")
maya.AddLine(orders.order_line("Blueberry muffin", 4, 3.25))
maya.AddLine(orders.order_line("Sourdough loaf", 1, 6.50))
maya.MarkPaid()
repository.Save(maya)

jordan = orders.Order("Jordan")
jordan.AddLine(orders.order_line("Cinnamon roll", 2, 3.75))
repository.Save(jordan)

for saved in repository.FindByCustomer("Maya"):
    print(f"Maya's order: ${saved.CalculateTotal():.2f}, paid: {saved.Paid}")
print(f"Jordan's order: ${jordan.CalculateTotal():.2f}, paid: {jordan.Paid}")

scones = orders.order_line("Cranberry scone", 12, 3.50)
try:
    orders.CheckStock(scones, 5)
except orders.out_of_stock as error:
    print(f"Can't take that order: {error}")
