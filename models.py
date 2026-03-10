# The four classes I have decided are: Customer, Menu, MenuItem, Order


class MenuItem:
    def __init__(self, name, price, category, popularity_rating):
        self.name = name
        self.price = price
        self.category = category
        self.popularity_rating = popularity_rating


class Menu:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def filter_by_category(self, category):
        return [item for item in self.items if item.category == category]

    def sort_by(self, key="price"):
        if key == "price":
            return sorted(self.items, key=lambda item: item.price)
        elif key == "popularity":
            return sorted(self.items, key=lambda item: item.popularity_rating, reverse=True)
        else:
            raise ValueError(f"Invalid sort key '{key}'. Use 'price' or 'popularity'.")


class Customer:
    def __init__(self, name):
        self.name = name
        self.purchase_history = []

    def add_order(self, order):
        self.purchase_history.append(order)

    def is_real_user(self):
        return bool(self.name)


class Order:
    def __init__(self):
        self.selected_items = []

    def add_item(self, item):
        self.selected_items.append(item)

    def compute_total(self):
        return sum(item.price for item in self.selected_items)
