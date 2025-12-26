
grocery_list = []
def add_item():
    name = input("Enter item name: ")
    qty = int(input("Enter quantity: "))
    price = float(input("Enter price: "))

    grocery_list.append({
        "name": name,
        "qty": qty,
        "price": price
    })

    print("Item added successfully!\n")


def view_items():
    if len(grocery_list) == 0:
        print("No items found!\n")
        return

    print("\n----- Grocery Items -----")
    for i in range(len(grocery_list)):
        item = grocery_list[i]
        print(f"{i+1}. {item['name']} | Qty: {item['qty']} | Price: ₹{item['price']}")
    print("--------------------------\n")


def update_item():
    view_items()
    if len(grocery_list) == 0:
        return

    item_no = int(input("Enter item number to update: ")) - 1

    if item_no >= 0 and item_no < len(grocery_list):
        grocery_list[item_no]["name"] = input("Enter new name: ")
        grocery_list[item_no]["qty"] = int(input("Enter new quantity: "))
        grocery_list[item_no]["price"] = float(input("Enter new price: "))
        print("Item updated successfully!\n")
    else:
        print("Invalid item number!\n")


def delete_item():
    view_items()
    if len(grocery_list) == 0:
        return

    item_no = int(input("Enter item number to delete: ")) - 1

    if item_no >= 0 and item_no < len(grocery_list):
        deleted_item = grocery_list.pop(item_no)
        print(f"{deleted_item['name']} deleted successfully!\n")
    else:
        print("Invalid item number!\n")


def total_cost():
    if len(grocery_list) == 0:
        print("No items to calculate!\n")
        return

    total = 0
    for item in grocery_list:
        total += item["qty"] * item["price"]

    print(f"Total Grocery Cost: ₹{total}\n")


def menu():
    while True:
        print("""
===== Grocery Management System =====
1. Add Item
2. View Items
3. Update Item
4. Delete Item
5. Total Cost
6. Exit
=====================================
""")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_item()
        elif choice == "2":
            view_items()
        elif choice == "3":
            update_item()
        elif choice == "4":
            delete_item()
        elif choice == "5":
            total_cost()
        elif choice == "6":
            print("Exiting... Thank you!")
            break
        else:
            print("Invalid choice! Try again.\n")


menu()
