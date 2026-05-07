# Inventory Management System

A Python inventory management system demonstrating advanced data structures, design patterns, and immutable state management. Built as part of WGU's D777 — Real Life Applications of Data Structures.

## Overview

This project implements a warehouse inventory system that covers five core operations: stock updates, space optimization, multi-warehouse scaling, immutable backups, and reporting. A second module (`RefactoredCode.py`) demonstrates the same domain refactored using three classic software design patterns.

## Features

- **Inventory Updates** — Track stock changes per SKU using a `defaultdict` and a `deque`-based order queue
- **Space Optimization** — Keep product lists sorted in O(log n) using binary insertion (`bisect.insort`)
- **Warehouse Scaling** — Add new warehouse nodes via a linked list structure with duplicate prevention
- **Immutable Backups** — Create point-in-time inventory snapshots using `pyrsistent.pmap` (persistent, immutable maps)
- **Reporting** — Generate summary stats (total items, average stock, low-stock alerts) using `pandas` and `numpy`

## Design Patterns (RefactoredCode.py)

| Pattern | Applied To | Purpose |
|---|---|---|
| Factory | Cart creation | Each user gets an independent cart instance |
| Strategy | Payment processing | Swap Credit Card / PayPal at runtime without changing client code |
| Repository | Inventory access | All stock reads/writes go through one interface |

## Tech Stack

- Python 3.x
- `pandas` — Inventory reporting and DataFrame operations
- `numpy` — Statistical calculations
- `pyrsistent` — Immutable persistent data structures
- `collections` — `defaultdict`, `deque`
- `bisect` — Efficient sorted insertion

## Project Structure

```
D777/
├── main.py            # Core inventory system with data structures
├── RefactoredCode.py  # Same domain refactored with design patterns
└── README.md
```

## Getting Started

**Install dependencies:**
```bash
pip install pandas numpy pyrsistent
```

**Run the full test suite:**
```bash
python main.py
```

**Run the design pattern examples:**
```bash
python RefactoredCode.py
```

## Example Output

```
--- TEST SUITE ---
Inventory: {'A101': 50, 'B202': 20}
Order queue: [('A101', 50), ('B202', 20)]
Error caught: Quantity cannot be negative.
Add product 15: {'smallest_item': 5, 'largest_item': 20, 'total_items': 4}
Snapshot: pmap({'A101': 50, 'B202': 20})
Immutable error: 'PMap' object does not support item assignment
Report current: {'total_items': 70, 'average_stock': 35.0, 'low_stock': []}
Report after low stock: {'total_items': 73, 'average_stock': 24.33, 'low_stock': ['C303']}
```

## Key Concepts Demonstrated

- Choosing the right data structure for each problem (hash maps, queues, sorted lists, linked lists)
- Immutable state management for safe concurrent snapshots
- Time and space complexity trade-offs
- Applying OOP design patterns to real-world inventory scenarios
