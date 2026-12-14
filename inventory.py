"""Inventory helpers for the warehouse service."""
import json
import os
from dataclasses import asdict, dataclass


@dataclass
class Item:
    sku: str
    name: str
    quantity: int
    unit_price: float


def total_value(items):
    return round(sum(i.quantity * i.unit_price for i in items), 2)


def low_stock(items, threshold=5):
    return [i.sku for i in items if i.quantity < threshold]


def to_json(items):
    """Serialise the inventory for the REST API."""
    return json.dumps([asdict(i) for i in items], sort_keys=True)


def normalise_sku(sku):
    """SKUs are stored upper-case without surrounding whitespace."""
    return sku.strip().upper()


def restock_plan(items, target=20):
    """Units to order so every item reaches `target` units, most urgent first."""
    plan={}
    for i in sorted(items, key=lambda i: i.quantity):
        if i.quantity < target:
            plan[i.sku]=target - i.quantiy
    return plan
def reorder_cost(items,target=20):
    prices = {i.sku: i.unit_price for i in items}
    return round(sum(prices[sku]*qty for sku, qty in restock_plan(items, target).items()), 2)
