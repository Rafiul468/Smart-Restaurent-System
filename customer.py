from datetime import datetime
from order import Order



class Notification:
    def __init__(self, massage):
        self.message = massage
        self.time = datetime.now().strftime("%H:%M:%S")

    def __str__(self):
        return f"({self.time}) {self.message}"


class Feedback:
    def __init__(self, customer_name, rating, comment="", photo = None):
        if not 1 <= rating <= 5:
            raise ValueError("Rating must be between 1 and 5")
        self.customer_name = customer_name
        self.rating = rating
        self.comment = comment
        self.photo = photo #photo link send korte parbe.

class Customer:
    def __init__(self, name, table_number, restaurent):
        self.name = name
        self.table_number = table_number
        self.restaurent = restaurent
        self.notifications = []

    def notify(self, massage):
        self.notifications.append(Notification(massage))

    def show_notifications(self):
        print(f"----Notifications for {self.name}----")
        for notf in self.notifications:
            print(notf)

    def place_order(self):
        order = Order(self)
        self.restaurent.orders.append(order)
        return order

    def pay_bill(self, order):
        order.paid = True
        print(f"{self.name} paid {order.total_bill()} tk for order #{order.order_id}")

    def give_feedback(self, rating, comment = "", photo = None):
        fb = Feedback(self.name, rating, comment, photo)
        self.restaurent.feedbacks.append(fb)
