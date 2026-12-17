class MenuItem:
    """Stores info about one item on the cafe menu."""
    def __init__(self, item_id, name, price):
        if price < 0:
            raise ValueError("Price cannot be below 0.")
        self.item_id = item_id
        self.name = name
        self.price = price

    def make_available(self):
            """Makes the menu item available for ordering."""
            self.available = True

    def make_unavailable(self):
                """Makes the menu item unavailable for ordering."""
                self.available = False

    def set_price(self, new_price):
                    """Sets a new price for the menu item."""
                    if new_price < 0:
                        raise ValueError("Price cannot be below 0.")
                    self.price = new_price

    def get_line(self):
              """Returns a text representation of the menu item.""" 
                        
              if self.available:
                        status = "Available"

              else:
                        status = "Unavailable"  
              return f"{self.name} - {self.price:.2f} EUR ({status})"

class order:
                        """Stores info about one order placed by a customer."""

                        def __init__(self, order_id, customer_name):
                            self.order_id = order_id
                            self.customer_name = customer_name
                            self.items = []

                        def add_item(self, item):
                          """adds a menu item to the order if it is available.""" 

                          if item.available:
                             self.items.append(item)

                        def remove_item(self, item_id):
                            """removes the first matching item by ID."""
                            for item in self.items: 
                                    if item.item_id == item_id:
                                        self.items.remove(item)
                                        return

                        def get_total(self):
                                """Returns the total price of the order."""
                                total = 0
                                for item in self.items:
                                    total += item.price
                                return round(total, 2)

                        def get_order_summary(self):
                                """Returns a text summary of the order."""
                                text = f"Order #{self.order_id} for {self.customer_name}:\n"
                                for item in self.items:
                                    text += f"- {item.name}: {item.price:.2f} EUR\n"
                                text += f"Total: {self.get_total():.2f} EUR"
                                return text

class bill:
    """calculates tax and final total for an order."""

    def __init__(self, order, tax_rate=0.10):
           """creates a bill for an order."""
           self.order = order
           self.tax_rate = tax_rate

    def get_tax(self):
              """calculate tax amount."""
              return round(self.order.get_total() * self.tax_rate, 2)
    
    def get_total(self):
           """calculate final total with tax."""
           return round(self.order.get_total() + self.get_tax(), 2)  

    def is_empty(self):
           """checks if the order has any items."""
           return len(self.order.items) == 0

    def receipt(self):
           """returns a text receipt for the order."""
           text = self.order.get_order_summary() + "\n"
           text += f"Tax: {self.get_tax():.2f} EUR\n"
           text += f"Final Total: {self.get_total():.2f} EUR"
           return text

    
    
           
          
        
                            



                               