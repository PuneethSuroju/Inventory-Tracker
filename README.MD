# Inventory Manager

A simple command-line inventory tracker built with Python and SQLite. Add items, update quantities, remove items, search, and view your full inventory — all stored persistently in a local database.

## Features

- **Add items** to the inventory with a name and quantity
- **Update quantities** for existing items
- **Remove items** from the inventory
- **Search** for an item by name
- **View** the complete inventory at any time
- Data persists between runs via a local SQLite database (`inventory.db`)
- Input validation ensures quantities are always valid integers

## Requirements

- Python 3.x

No external dependencies — `sqlite3` is part of the Python standard library.

## Usage

Run the script from your terminal:

```bash
python3 inventory_tracker.py
```

You'll be greeted with a menu:

```
1. Add To Inventory
2. Update Quantity
3. Remove Item
4. View Inventory
5. Search Item
6. Exit
----------------------
```

Enter the number for the action you'd like to take and follow the prompts.

## Example

```
Choice: 1
Item: Apples
Quantity: 50

Choice: 4
Item: Apples  Quantity: 50
```

## How It Works

On startup, the script connects to `inventory.db` (creating it if it doesn't exist) and ensures an `inventory` table is present. Each menu option maps to a function that runs the corresponding SQL query and commits the change. The program loops until you choose to exit, at which point the database connection is closed cleanly.

## Database Schema

| Column     | Type    | Description              |
|------------|---------|--------------------------|
| `item`     | TEXT    | Name of the item         |
| `quantity` | INTEGER | Number of units in stock |