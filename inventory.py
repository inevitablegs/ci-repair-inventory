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
