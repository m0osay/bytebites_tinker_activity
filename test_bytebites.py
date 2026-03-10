import pytest
from models import MenuItem, Menu, Customer, Order


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture
def sample_items():
    return [
        MenuItem("Spicy Burger", 8.99, "Food", 4.5),
        MenuItem("Large Soda",   2.49, "Drinks", 4.0),
        MenuItem("Lemonade",     3.00, "Drinks", 3.8),
        MenuItem("Brownie",      4.50, "Desserts", 4.7),
    ]

@pytest.fixture
def menu(sample_items):
    m = Menu()
    for item in sample_items:
        m.add_item(item)
    return m

@pytest.fixture
def order(sample_items):
    o = Order()
    o.add_item(sample_items[0])  # Spicy Burger  8.99
    o.add_item(sample_items[1])  # Large Soda    2.49
    return o


# ---------------------------------------------------------------------------
# Order — compute_total
# ---------------------------------------------------------------------------

def test_compute_total_with_multiple_items(order):
    assert order.compute_total() == pytest.approx(11.48)

def test_compute_total_empty_order():
    assert Order().compute_total() == 0.0


# ---------------------------------------------------------------------------
# Menu — filter_by_category
# ---------------------------------------------------------------------------

def test_filter_by_category_returns_matching_items(menu):
    drinks = menu.filter_by_category("Drinks")
    assert len(drinks) == 2
    assert all(item.category == "Drinks" for item in drinks)

def test_filter_by_category_no_match_returns_empty_list(menu):
    assert menu.filter_by_category("Sushi") == []


# ---------------------------------------------------------------------------
# Menu — sort_by
# ---------------------------------------------------------------------------

def test_sort_by_price_ascending(menu):
    sorted_items = menu.sort_by("price")
    prices = [item.price for item in sorted_items]
    assert prices == sorted(prices)

def test_sort_by_popularity_descending(menu):
    sorted_items = menu.sort_by("popularity")
    ratings = [item.popularity_rating for item in sorted_items]
    assert ratings == sorted(ratings, reverse=True)

def test_sort_by_invalid_key_raises_error(menu):
    with pytest.raises(ValueError):
        menu.sort_by("calories")


# ---------------------------------------------------------------------------
# Customer
# ---------------------------------------------------------------------------

def test_is_real_user_with_valid_name():
    assert Customer("Alice").is_real_user() is True

def test_is_real_user_with_empty_name():
    assert Customer("").is_real_user() is False

def test_add_order_updates_purchase_history(order):
    customer = Customer("Alice")
    customer.add_order(order)
    assert len(customer.purchase_history) == 1
    assert customer.purchase_history[0] is order
