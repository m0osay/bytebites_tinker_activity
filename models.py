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
        pass

    def filter_by_category(self, category):
        pass


class Customer:
    def __init__(self, name):
        self.name = name
        self.purchase_history = []

    def add_order(self, order):
        pass

    def is_real_user(self):
        pass


class Order:
    def __init__(self):
        self.selected_items = []

    def add_item(self, item):
        pass

    def compute_total(self):
        pass