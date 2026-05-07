# ------------------------------
# Snippet 1: Cart Component (Factory Pattern)
# ------------------------------

class Cart:
    def __init__(self):
        self.items = []

    def add_item(self, item, quantity):
        self.items.append((item, quantity))
        print(f"Added {quantity} {item}(s) to cart.")

# Factory class to create independent carts
class CartFactory:
    @staticmethod
    def create_cart():
        return Cart()

# Usage example
user1_cart = CartFactory.create_cart()
user1_cart.add_item("Apple", 2)

user2_cart = CartFactory.create_cart()
user2_cart.add_item("Banana", 3)


# ------------------------------
# Snippet 2: Payment Component (Strategy Pattern)
# ------------------------------

class PaymentProcessor:
    def process_payment(self, amount):
        pass

class CreditCardProcessor(PaymentProcessor):
    def process_payment(self, amount):
        print(f"Processing {amount} via Credit Card.")

class PayPalProcessor(PaymentProcessor):
    def process_payment(self, amount):
        print(f"Processing {amount} via PayPal.")

# Client class injects the processor (Strategy)
class Checkout:
    def __init__(self, processor: PaymentProcessor):
        self.processor = processor

    def pay(self, amount):
        self.processor.process_payment(amount)

# Usage example
checkout1 = Checkout(CreditCardProcessor())
checkout1.pay(100)

checkout2 = Checkout(PayPalProcessor())
checkout2.pay(200)


# ------------------------------
# Snippet 3: Inventory Component (Repository Pattern)
# ------------------------------

class InventoryRepository:
    def __init__(self):
        self.stock = {}

    def add_item(self, item, quantity):
        self.stock[item] = self.stock.get(item, 0) + quantity
        print(f"Added {quantity} {item}(s) to inventory.")

    def remove_item(self, item, quantity):
        if self.stock.get(item, 0) >= quantity:
            self.stock[item] -= quantity
            print(f"Removed {quantity} {item}(s) from inventory.")
        else:
            print(f"Not enough {item} in stock to remove {quantity} units.")

    def get_stock(self, item):
        return self.stock.get(item, 0)

# Usage example
inventory_repo = InventoryRepository()
inventory_repo.add_item("Widget", 10)
inventory_repo.remove_item("Widget", 3)
