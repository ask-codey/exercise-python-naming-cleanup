"""Tests for orders.py. Each one reaches the code by the name PEP 8 gives it, so it fails until you rename that
name, and passes once you have. The code already works, so the values never change: only the names do.
You don't need to change this file."""

import pytest

import orders


def named(name, what):
    """What orders.py calls `name`, or a failed test that says which name to rename."""
    if not hasattr(orders, name):
        pytest.fail(f"orders.py has no {name} yet. Rename the {what} to {name}.")
    return getattr(orders, name)


def test_the_sales_tax_rate_is_the_constant_sales_tax_rate_0_08():
    assert named("SALES_TAX_RATE", "sales tax rate (salesTaxRate)") == 0.08


def test_an_order_line_of_4_blueberry_muffins_at_3_25_keeps_product_quantity_and_unit_price():
    order_line_class = named("OrderLine", "class order_line")
    line = order_line_class(product="Blueberry muffin", quantity=4, unit_price=3.25)
    assert (line.product, line.quantity, line.unit_price) == ("Blueberry muffin", 4, 3.25)


def test_line_total_of_4_muffins_at_3_25_is_13_00():
    line = named("OrderLine", "class order_line")("Blueberry muffin", 4, 3.25)
    assert hasattr(line, "line_total"), "An OrderLine has no line_total() method yet. Rename LineTotal to line_total."
    assert line.line_total() == 13.00


def test_the_exception_is_out_of_stock_error():
    error_class = named("OutOfStockError", "exception class out_of_stock")
    assert issubclass(error_class, Exception)


def test_check_stock_raises_out_of_stock_error_for_12_scones_with_5_on_the_shelf():
    check_stock = named("check_stock", "function CheckStock")
    error_class = named("OutOfStockError", "exception class out_of_stock")
    scones = named("OrderLine", "class order_line")("Cranberry scone", 12, 3.50)
    with pytest.raises(error_class, match="Only 5 Cranberry scone left"):
        check_stock(line=scones, in_stock=5)


def test_check_stock_does_nothing_for_4_muffins_with_12_on_the_shelf():
    check_stock = named("check_stock", "function CheckStock")
    muffins = named("OrderLine", "class order_line")("Blueberry muffin", 4, 3.25)
    assert check_stock(line=muffins, in_stock=12) is None


def test_the_internal_helper_round_money_rounds_13_999_to_14_0():
    round_money = named("_round_money", "function RoundMoney (only this file uses it, so it's internal)")
    assert round_money(amount=13.999) == 14.0


def test_a_new_order_for_maya_has_her_name_no_lines_and_is_not_paid():
    order = orders.Order(customer="Maya")
    assert hasattr(order, "customer"), "An Order has no customer yet. Rename self.Customer to self.customer."
    assert hasattr(order, "lines"), "An Order has no lines yet. Rename self.Lines to self.lines."
    assert hasattr(order, "is_paid"), "An Order has no is_paid yet. Rename self.Paid to self.is_paid."
    assert (order.customer, order.lines, order.is_paid) == ("Maya", [], False)


def test_mark_paid_makes_is_paid_true():
    order = orders.Order("Maya")
    assert hasattr(order, "mark_paid"), "An Order has no mark_paid() method yet. Rename MarkPaid to mark_paid."
    order.mark_paid()
    assert getattr(order, "is_paid", None) is True


def test_mayas_order_of_4_muffins_and_1_sourdough_loaf_totals_21_06_with_tax():
    order_line_class = named("OrderLine", "class order_line")
    order = orders.Order("Maya")
    assert hasattr(order, "add_line"), "An Order has no add_line() method yet. Rename AddLine to add_line."
    assert hasattr(order, "calculate_total"), "An Order has no calculate_total() yet. Rename CalculateTotal."
    order.add_line(line=order_line_class("Blueberry muffin", 4, 3.25))
    order.add_line(line=order_line_class("Sourdough loaf", 1, 6.50))
    assert order.calculate_total() == 21.06
