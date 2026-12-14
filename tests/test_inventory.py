import json

from inventory import (Item, low_stock, normalise_sku, reorder_cost, restock_plan, to_json,
                       total_value)

ITEMS = [Item("A-1", "Bolt", 100, 0.25), Item("B-2", "Nut", 3, 0.10), Item("C-3", "Washer", 0, 0.05)]


def test_total_value():
    assert total_value(ITEMS) == 25.3


def test_low_stock():
    assert low_stock(ITEMS) == ["B-2", "C-3"]


def test_to_json():
    assert json.loads(to_json(ITEMS[:1])) == [{"name": "Bolt", "quantity": 100, "sku": "A-1", "unit_price": 0.25}]


def test_normalise_sku():
    assert normalise_sku("  a-1 ") == "A-1"


def test_restock_plan_rounds_up_to_packs():
    assert restock_plan(ITEMS) == {"B-2": 20, "C-3": 20}


def test_reorder_cost():
    assert reorder_cost(ITEMS) == 3.0
