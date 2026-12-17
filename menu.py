class MenuItem:
    def __init__(self, item_id, name, price):
        self.item_id = item_id
        self.name = name
        self.price = price

    def __str__(self):
        return f"[{self.item_id}] {self.name} - {self.price} tk"


class Menu:
    def __init__(self):
        self.items = {}

    def add_item(self, item):
        self.items[item.item_id] = item

    def get_item(self, item_id):
        return self.items.get(item_id)

    def show(self):
        print("-----MENU-----")
        for item in self.items.values():
            print(item)