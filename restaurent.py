from menu import Menu

class Restaurent:
    def __init__(self, name, total_tables = 12):
        self.name = name
        self.total_tables = total_tables
        self.menu = Menu()
        self.orders = []
        self.feedbacks = []
