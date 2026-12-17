from manager import Cafemanager
from models import bill

my_cafe = Cafemanager()

try:
    my_cafe.load_menu()
except FileNotFoundError:
    print("menu.txt not found.")

while True:
    print("\n1. See Menu")
    print("2. New Order")
    print("3. Add Item")
    print("4. Pay and save")
    print("5. Exit")

    choice = input("Pick 1-5: ")

    if choice == "1":
        for item in my_cafe.menu:
            print(item.get_line())
          
    elif choice == "2":
        name = input("Customer name: ")
        my_cafe.create_order(name)
        print("order started!")

    elif choice == "3":
        if my_cafe.current_order is None:
            print("Start an order first!")
        else:
            item_id = input("Item number: ")
            found = my_cafe.find_item(item_id)
            if found is None:
                print("Wrong item number.")

            else:
                my_cafe.current_order.add_item(found)
                print("Added:", found.name)

    elif choice == "4":
        if my_cafe.current_order is None:
            print("No order to pay.")
        else:
            current_bill = bill(my_cafe.current_order)
            print(current_bill.receipt())
            my_cafe.save_receipt(current_bill)
            print("Saved to sales.txt!")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Please enter 1, 2, 3, 4, or 5.")