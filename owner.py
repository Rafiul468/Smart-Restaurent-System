from staff import Staff
from order import Order


class Owner(Staff):
    def view_repport(self, restaurent):
        confirmed = [o for o in restaurent.orders if o.status != Order.PENDING]
        sales = sum(o.total_bill() for o in confirmed if o.paid)
        print("====== OWNER REPORT ======")
        print(f"Confirmed orders: {len(confirmed)}")
        print(f"Total sales     : {sales} TK")
        if restaurent.feedbacks:
            avg = sum(f.rating for f in restaurent.feedbacks) / len(restaurent.feedbacks)
            print(f"Average rating      : {avg:.1f} / 5 ({len(restaurent.feedbacks)} feedbacks)")
        for o in confirmed:
            print(f"Order #{o.order_id} | Table {o.table_number} | {o.total_bill()} TK | {o.status}")
