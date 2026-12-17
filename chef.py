from staff import Staff
from order import Order

class Chef(Staff):
    def __init__(self, name):
        super().__init__(name)
        self.queue = []

    def receive_order(self, order):
        self.queue.append(order)

    def show_cooking_list(self):
        print(f"-------Cooking list for chef {self.name}-------")
        for order in self.queue:
            print(f"Order #{order.order_id} (Table {order.table_number})")
        for oi in order.items.values():
            print(f" {oi.menu_item.name} x {oi.quantity}")

    def start_cooking(self, order):
        order.status = Order.COOKING

    def finish_cooking(self, order, waiter):
        order.status = Order.READY
        self.queue.remove(order)
        waiter.recive_order(order)