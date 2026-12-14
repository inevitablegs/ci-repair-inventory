"""Inventory helpers for the warehouse service."""
import json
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


def restock_plan(items, target=20, pack_size=10):
    """Units to order per SKU so stock reaches `target`, rounded up to whole packs."""
    plan = {}
    for item in items:
        missing = target - item.quantiy
        if missing > 0:
            plan[item.sku] = math.ceil(missing / pack_size) * pack_size
    return plan


def reorder_cost(items, target=20, pack_size=10):
    prices = {item.sku: item.unit_price for item in items}
    plan = restock_plan(items, target, pack_size)
    return round(sum(prices[sku] * qty for sku, qty in plan.items()), 2)
