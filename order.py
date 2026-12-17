from datetime import datetime

class OrderItem:
    def __init__(self, menu_item, quantity):
        self.menu_item = menu_item
        self.quantity = quantity

    def total(self):
        return self.menu_item.price * self.quantity


class Order:
    PENDING =  "Penging"
    CONFIRMED = "Confirmed"
    BILL_CONFIRMED = "Bill_Confirmed"
    COOKING = "Cooking"
    READY = "Ready"
    SERVED = "Served"

    _counter = 0

    def __init__(self, customer):
        Order._counter +=1
        self.order_id = Order._counter
        self.customer = customer
        self.table_number = customer.table_number
        self.items = {} # item_id --> OrderItem
        self.status = Order.PENDING
        self.estimated_minutes = None 
        self.paid = False
        self.created_at = datetime.now()



        #manager confrom korar ag projonto......
    def add_item(self, menu_item, quantity = 1):
        if self.status != Order.PENDING:
            print("Order already confirmed, Connot add items.")
            return

        if menu_item.item_id in self.items:
            self.items[menu_item.item_id].quantity += quantity
        else:
            self.items[menu_item.item_id] = OrderItem(menu_item, quantity)

    def remove_item(self, item_id):
        if self.status != Order.PENDING:
            print("Order already confirmed, cannot delet items.")
            return
        self.items.pop(item_id, None)

    def total_bill(self):
        return sum(oi.total() for oi in self.items.values())

    def show(self):
        print(f"\n Order #{self.order_id} | Table {self.table_number} | {self.status}")
        for oi in self.items.values():
            print(f"{oi.menu_item.name} x {oi.quantity} = {oi.total()} tk")
        print(f"Total: {self.total_bill()} tk")