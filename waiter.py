from staff import Staff
from order import Order

class Waiter(Staff):
    def __init__(self, name):
        super().__init__(name)
        self.ready_orders = []

    def recive_order(self, order):
        self.ready_orders.append(order)
        print(f"Waiter {self.name}: order #{order.order_id} ready or table {order.table_number}")

    def serve(self, order):
        order.status = Order.SERVED
        self.ready_orders.remove(order)
        order.customer.notify(f"Your Food for Order #{order.order_id} has arrived at your table!")
        