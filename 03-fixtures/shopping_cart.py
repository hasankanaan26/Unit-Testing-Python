# A simple shopping cart, used as the example for fixtures in this lesson.
class Cart:
    def __init__(self):
        # items maps name -> price.
        self.items = {}

    def add(self, item, price):
        self.items[item] = price

    def remove(self, item):
        del self.items[item]

    def total(self):
        return sum(self.items.values())

    # Returns the discounted total. `percent` is a number like 10 for 10% off.
    def apply_discount(self, percent):
        return self.total() * (1 - percent / 100)
