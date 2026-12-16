from datetime import date


class Order:
    STATUS = ["pending", "paid"]

    def __init__(self, artworks, total, order_date=None, status="pending"):
        if not artworks:
            raise ValueError("At least one artwork needed to order")

        self.artworks = list(artworks)
        self.total = total
        self.order_date = order_date or str(date.today())
        self.status = status

    @property
    def total(self):
        return self.__total

    @total.setter
    def total(self, total):
        if not isinstance(total, (int, float)) or isinstance(total, bool):
            raise ValueError("Total must be a number")
        elif total <= 0:
            raise ValueError("Total must be greater than 0")

        self.__total = total

    @property
    def status(self):
        return self.__status

    @status.setter
    def status(self, status):
        status = status.strip().lower()

        if status not in Order.STATUS:
            raise ValueError("Status must be pending or paid")

        self.__status = status

    def mark_paid(self):
        if self.__status == "paid":
            raise ValueError("Order is already paid")

        self.__status = "paid"

    def __str__(self):
        titles = []
        for artwork in self.artworks:
            titles.append(artwork.title)
        return (
            f"Artworks: {', '.join(titles)}\n"
            f"Total:    KES {self.total}\n"
            f"Date:     {self.order_date}\n"
            f"Status:   {self.status}\n"
        )


if __name__ == "__main__":
    from classes.artwork import Artwork

    try:
        order = Order([Artwork("Silent Horizons", "Painting", "medium", 45000)], 45000)
        print(order)
        order.mark_paid()
        order.mark_paid()
    except ValueError as e:
        print(f"error: {e}")

    try:
        Order([], 100)
        print("NOT rejected")
    except ValueError as e:
        print(f"Rejected order: {e}")