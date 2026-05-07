from collections import defaultdict, deque
from bisect import insort
from pyrsistent import pmap
import pandas as pd
import numpy as np

# 1. Inventory update
def update_inventory(inventory, sku, qty, order_queue=None):
    """Update stock for a SKU and track orders."""
    if qty == 0:
        return inventory
    if qty < 0:
        raise ValueError("Quantity cannot be negative.")

    inventory[sku] += qty
    if order_queue is not None:
        order_queue.append((sku, qty))
    return inventory

# 2. Space optimization
def optimize_space(products, new_product=None):
    """Keep products sorted and return smallest/largest/total."""
    if new_product is not None:
        insort(products, new_product)
    if not products:
        return "No products available."
    return {"smallest_item": products[0], "largest_item": products[-1], "total_items": len(products)}

# 3. Scalability
class WarehouseNode:
    def __init__(self, warehouse_id, next_node=None):
        self.warehouse_id = warehouse_id
        self.next = next_node

def scale_inventory(warehouses, new_warehouse):
    """Add a new warehouse, prevent duplicates."""
    if new_warehouse in warehouses:
        raise ValueError(f"{new_warehouse} already exists.")
    warehouses[new_warehouse] = WarehouseNode(new_warehouse)
    return warehouses

# 4. Backup
def backup_inventory(inventory):
    """Make an immutable snapshot."""
    return pmap(inventory)

# 5. Report
def generate_report(inventory):
    """Summarize inventory totals and low stock."""
    if not inventory:
        return "No data available"
    df = pd.DataFrame(list(inventory.items()), columns=["SKU", "Quantity"])
    return {
        "total_items": df["Quantity"].sum(),
        "average_stock": np.mean(df["Quantity"]),
        "low_stock": df[df["Quantity"] < 5]["SKU"].tolist()
    }

# Test everything
if __name__ == "__main__":
    print("--- TEST SUITE ---")
    inventory = defaultdict(int)
    order_queue = deque()

    # update_inventory tests
    update_inventory(inventory, "A101", 50, order_queue)
    update_inventory(inventory, "B202", 20, order_queue)
    print("Inventory:", dict(inventory))
    print("Order queue:", list(order_queue))
    update_inventory(inventory, "C303", 0, order_queue)
    try:
        update_inventory(inventory, "C303", -5)
    except ValueError as e:
        print("Error caught:", e)

    # optimize_space tests
    products = [5, 10, 20]
    print("Add product 15:", optimize_space(products, 15))
    print("Empty products:", optimize_space([]))

    # scale_inventory tests
    warehouses = {}
    scale_inventory(warehouses, "W1")
    scale_inventory(warehouses, "W2")
    print("Warehouses:", list(warehouses.keys()))
    try:
        scale_inventory(warehouses, "W1")
    except ValueError as e:
        print("Duplicate error:", e)
    scale_inventory(warehouses, "")
    scale_inventory(warehouses, 123)
    print("After edge cases:", list(warehouses.keys()))

    # backup_inventory tests
    snapshot = backup_inventory(inventory)
    print("Snapshot:", snapshot)
    try:
        snapshot['A101'] = 100
    except TypeError as e:
        print("Immutable error:", e)

    # generate_report tests
    print("Report current:", generate_report(inventory))
    print("Report empty:", generate_report({}))
    update_inventory(inventory, "C303", 3)
    print("Report after low stock:", generate_report(inventory))
