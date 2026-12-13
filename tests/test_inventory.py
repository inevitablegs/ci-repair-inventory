from inventory import Item, low_stock, total_value

ITEMS = [Item("A-1", "Bolt", 100, 0.25), Item("B-2", "Nut", 3, 0.10), Item("C-3", "Washer", 0, 0.05)]


def test_total_value():
    assert total_value(ITEMS) == 25.3


def test_low_stock():
    assert low_stock(ITEMS) == ["B-2", "C-3"]
