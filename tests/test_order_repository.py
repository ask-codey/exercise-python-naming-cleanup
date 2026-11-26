"""Tests for the order repository. They import it by the module name PEP 8 gives it, order_repository, so every
test here fails until the file is renamed, and then each one checks a name inside it.
You don't need to change this file."""

import importlib

import pytest

import orders


def repository_module():
    """The module order_repository, or a failed test that says to rename the file."""
    try:
        return importlib.import_module("order_repository")
    except ModuleNotFoundError:
        pytest.fail("There's no order_repository.py yet. Rename the file OrderRepository.py to order_repository.py, "
                    "and change its import in main.py.")


def new_repository():
    module = repository_module()
    if not hasattr(module, "OrderRepository"):
        pytest.fail("order_repository.py has no OrderRepository yet. Rename the class orderRepository.")
    return module.OrderRepository()


def test_a_new_order_repository_has_no_saved_orders():
    repository = new_repository()
    assert hasattr(repository, "saved_orders"), "No saved_orders yet. Rename self.SavedOrders to self.saved_orders."
    assert repository.saved_orders == []


def test_saving_mayas_order_keeps_it_in_saved_orders():
    repository = new_repository()
    assert hasattr(repository, "save"), "An OrderRepository has no save() method yet. Rename Save to save."
    maya = orders.Order("Maya")
    repository.save(new_order=maya)
    assert getattr(repository, "saved_orders", None) == [maya]


def test_find_by_customer_maya_finds_only_mayas_order():
    repository = new_repository()
    assert hasattr(repository, "find_by_customer"), "No find_by_customer() yet. Rename FindByCustomer."
    maya = orders.Order("Maya")
    jordan = orders.Order("Jordan")
    repository.save(maya)
    repository.save(jordan)
    assert repository.find_by_customer(customer_name="Maya") == [maya]
