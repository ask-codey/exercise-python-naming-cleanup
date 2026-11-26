"""Maple Street Bakery's online orders: a customer's order, its lines, the stock check and the total.

The code works: run main.py and it prints the right totals. But three developers wrote it, each with their own
habits, and the names break PEP 8 all over the place. Rename every name the README lists. For you to finish.

What each name should become is in the README, under "The names to fix".
"""

salesTaxRate = 0.08


class out_of_stock(Exception):
    """Raised when an order line asks for more than the bakery has on the shelf."""


class order_line:
    """One line of an order: a product, how many, and the price of one."""

    def __init__(self, Product, Quantity, unitPrice):
        self.Product = Product
        self.Quantity = Quantity
        self.unitPrice = unitPrice

    def LineTotal(this):
        return this.Quantity * this.unitPrice


def CheckStock(Line, inStock):
    """Raise out_of_stock when the line asks for more than inStock; otherwise do nothing."""
    if Line.Quantity > inStock:
        raise out_of_stock(f"Only {inStock} {Line.Product} left")


def RoundMoney(Amount):
    """Round an amount of money to cents. Only this file uses it."""
    return round(Amount, 2)


class Order:
    """A customer's order: its lines, and whether it's paid."""

    def __init__(self, Customer):
        self.Customer = Customer
        self.Lines = []
        self.Paid = False

    def AddLine(self, Line):
        self.Lines.append(Line)

    def MarkPaid(self):
        self.Paid = True

    def CalculateTotal(self):
        Subtotal = sum(Line.LineTotal() for Line in self.Lines)
        return RoundMoney(Subtotal * (1 + salesTaxRate))
