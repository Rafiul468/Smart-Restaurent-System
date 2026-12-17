from menu import MenuItem
from restaurent import Restaurent
from scanner import Scanner
from chef import Chef
from waiter import Waiter
from owner import Owner
from manager import Manager


def setup_restaurant():
    restaurent = Restaurent("Smart Restaurant", total_tables = 10)
    restaurent.menu.add_item(MenuItem(1, "Chickn Biriyani", 250))
    restaurent.menu.add_item(MenuItem(2, "Beef Tehari", 220))
    restaurent.menu.add_item(MenuItem(3, "Borhani", 50))
    return restaurent


def main():
    restaurent = setup_restaurant()
    scanner = Scanner(restaurent)

    manager = Manager("Rahim")
    chef = Chef("Karim")
    waiter = Waiter("Jamal")
    owner = Owner("Sir")

    qr_code =scanner.generator_qr(5)
    customer = scanner.scan(qr_code, "Sakib")
    if customer is None:
        return

    restaurent.menu.show()

    order = customer.place_order()
    order.add_item(restaurent.menu.get_item(1), 2)
    order.add_item(restaurent.menu.get_item(3), 2)
    order.add_item(restaurent.menu.get_item(2), 1)
    order.remove_item(2)
    order.show()

    manager.confirm_order(order, 20)
    order.add_item(restaurent.menu.get_item(2))

    customer.pay_bill(order)
    manager.confirm_bill(order, chef)

    chef.show_cooking_list()
    chef.start_cooking(order)
    chef.finish_cooking(order, waiter)
    waiter.serve(order)

    customer.show_notifications()
    customer.give_feedback(5, "khub moja hoise!", "food.jpg")

    owner.view_repport(restaurent)

if __name__ == "__main__":
    main()