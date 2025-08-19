# Coffee Shop Management System Project - (Menu-driven program)

coffee_menu = {
    1: {"item": "Espresso", "price": 120},
    2: {"item": "Cappuccino", "price": 150},
    3: {"item": "Latte", "price": 170},
    4: {"item": "Cold Coffee", "price": 130},
    5: {"item": "Black Coffee", "price": 100}
}

orders = []  # to store all customer orders

def show_menu():
    print("\n--- Coffee Shop Menu ---")
    for key, value in coffee_menu.items():
        print(f"{key}. {value['item']} - ₹{value['price']}")

def take_order():
    show_menu()
    try:
        choice = int(input("\nEnter the coffee number you want to order: "))
        if choice in coffee_menu:
            qty = int(input("Enter quantity: "))
            order = {
                "item": coffee_menu[choice]["item"],
                "price": coffee_menu[choice]["price"],
                "qty": qty,
                "total": coffee_menu[choice]["price"] * qty
            }
            orders.append(order)
            print(f"\n {qty} {order['item']} added to your order.")
        else:
            print(" Invalid choice! Please try again.")
    except ValueError:
        print(" Invalid input! Please enter numbers only.")

def view_orders():
    if not orders:
        print("\n No orders yet!")
        return
    print("\n--- Current Orders ---")
    grand_total = 0
    for idx, order in enumerate(orders, start=1):
        print(f"{idx}. {order['item']} x {order['qty']} = ₹{order['total']}")
        grand_total += order['total']
    print(f"\nTotal Bill: ₹{grand_total}")

def remove_order():
    view_orders()
    if not orders:
        return
    try:
        order_no = int(input("\nEnter order number to remove: "))
        if 1 <= order_no <= len(orders):
            removed = orders.pop(order_no - 1)
            print(f" Removed {removed['item']} from order.")
        else:
            print(" Invalid order number!")
    except ValueError:
        print(" Please enter a valid number!")

def main():
    while True:
        print("\n===== Welcome TO Coffee Shop =====")
        print("1. Show Menu")
        print("2. Take Order")
        print("3. View Orders & Bill")
        print("4. Remove an Order")
        print("5. Exit")
        
        try:
            choice = int(input("Enter your choice: "))
            if choice == 1:
                show_menu()
            elif choice == 2:
                take_order()
            elif choice == 3:
                view_orders()
            elif choice == 4:
                remove_order()
            elif choice == 5:
                print("\n Thank you for visiting our Coffee Shop! ")
                break
            else:
                print(" Invalid choice! Please try again.")
        except ValueError:
            print(" Please enter numbers only.")

main()
