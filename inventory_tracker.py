import sqlite3

connection = sqlite3.connect("inventory.db")
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS inventory (

        item TEXT,
        quantity INTEGER
    )
""")

connection.commit()

def add_to_inventory():
    item = input("Item: ")
    while True:
        try:
            quantity = int(input("Quantity: "))
            break
        except ValueError:
            print("Please enter a quantity")

    cursor.execute(
        "INSERT INTO inventory (item, quantity) VALUES (?, ?)",
        (item, quantity)
    )

    connection.commit()

def update_quantity():
    item = input("Which item would you like to update: ")
    while True:
        try:
            quantity = int(input("New quantity: "))
            break
        except ValueError:
            print("Please enter a quantity")
    cursor.execute(
        "UPDATE inventory SET quantity = ? WHERE item = ?",
        (quantity, item)
    )
    connection.commit()
    if cursor.rowcount == 0:
        print("Item not found")
    else:
        print("Updated")

def delete_item():
    item = input("Which item would you like to remove from inventory: ")
    cursor.execute(
        "DELETE FROM inventory WHERE item = ?",
        (item,)
    )
    connection.commit()
    if cursor.rowcount == 0:
        print("Item not found")
    else:
        print("Deleted")

def view_inventory():
    cursor.execute("SELECT * FROM inventory")
    rows = cursor.fetchall()

    for row in rows:
        item, quantity = row
        print(f"Item: {item}  Quantity: {quantity}")

def search_item():
    item = input("Search for item: ")
    cursor.execute("SELECT * FROM inventory WHERE ITEM = ?", (item,))
    row = cursor.fetchone()
    if row:
        print(f"Item: {row[0]} Quantity: {row[1]}")
    else:
        print("Item not found")
        
while True:
    print("1. Add To Inventory")
    print("2. Update Quantity")
    print("3. Remove Item")
    print("4. View Inventory")
    print("5. Search Item")
    print("6. Exit")
    print("----------------------")
    print()
    option = input("Choice: ")

    if option == "1":
        add_to_inventory()
        print()

    elif option == "2":
        update_quantity()
        print()

    elif option == "3":
        delete_item()
        print()

    elif option == "4":
        view_inventory()
        print()

    elif option == "5":
        search_item()
        print()

    elif option == "6":
        break

    else:
        print("Please enter a valid option.")

connection.close()


    