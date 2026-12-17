from models import MenuItem, order, bill


class Cafemanager:
    """Manages the cafe's menu, orders, and file saving."""

    def __init__(self, menu_file="menu.txt", sales_file="sales.txt"):
        """set up file names and lists."""
        self.menu_file = menu_file
        self.sales_file = sales_file
        self.menu = []
        self.orders = []
        self.current_order = None

    def load_menu(self):
        """read menu items from menu.txt."""
        self.menu = []
        with open(self.menu_file, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split(",")
                if len(parts) == 4:
                    available = parts[3].lower() == "yes"
                    item = MenuItem(parts[0], parts[1], float(parts[2]))
                    if available:
                        item.make_available()
                    else:
                        item.make_unavailable()
                    self.menu.append(item)

    def find_item(self, item_id):
        """find and return a MenuItem by its ID"""
        for item in self.menu:
            if str(item.item_id).strip() == str(item_id).strip():
                return item
        return None

    def create_order(self, customer):
        """create a new order for a customer."""
        order_id = len(self.orders) + 1
        new_order = order(order_id, customer)
        self.orders.append(new_order)
        self.current_order = new_order
        return new_order

    def save_receipt(self, bill):
        """append a finished receipt to sales.txt."""
        with open(self.sales_file, "a", encoding="utf-8") as file:
            file.write(bill.receipt() + "\n---\n")

    def save_bill(self, bill):
        """Save a printed bill receipt toa text file."""
        with open("bills.txt", "a", encoding="utf-8") as file:
            file.write(bill.receipt() + "\n" + "-" * 30 + "\n")