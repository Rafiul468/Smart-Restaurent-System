from customer import Customer


class Scanner:
    def __init__(self, restaurent):
        self.restaurent = restaurent

    #protiti table e ekta OR Scanner thakbe
    def generator_qr(self, table_number):
        return f"{self.restaurent.name} | TABLE-{table_number}"

    def scan(self, qr_code, customer_name):
        try:
            name, table_part = qr_code.split("|")
            table_number = int(table_part.replace("TABLE-", ""))
        except ValueError:
            print("Invalid OR code.")
            return None

        if name != self.restaurent.name or not 1 <= table_number <= self.restaurent.total_tables:
            print("Invalid OR code.")
            return None

        print(f"OR Scanner: {customer_name} is at table {table_number}")
        return Customer(customer_name, table_number, self.restaurent)