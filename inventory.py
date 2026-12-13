"""Inventory helpers for the warehouse service."""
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
