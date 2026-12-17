from staff import Staff
from order import Order

class Manager(Staff):
    def confirm_order(self, order, minutes):
        if order.status != Order.PENDING:
            print("Only pending orders can be confirmed.")
            return
        order.status = Order.CONFIRMED
        order.estimated_minutes = minutes
        order.customer.notify (f"Order #{order.order_id} confirmed. Food Willarrive in about {minutes} minutes.")

    def confirm_bill(self, order, chef):
        if order.status != Order.CONFIRMED or not order.paid:
            print("Order must be confirmed and bill paid first.")
            return
        order.status = Order.BILL_CONFIRMED
        order.customer.notify(f"Payment received for order #{order.order_id}.")
        chef.receive_order(order)