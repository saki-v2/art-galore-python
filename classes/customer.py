from classes.person import Person

class Customer(Person):
    def __init__(self, name, email):
        super().__init__(name, email)
        self.__cart = []
        self.__orders = []

    @property
    def cart(self):
        return list(self.__cart)

    @property
    def orders(self):
        return list(self.__orders)

    def add_to_cart(self, artwork):
        if artwork in self.__cart:
            raise ValueError("Artwork is already in cart")
        self.__cart.append(artwork)

    def remove_from_cart(self, artwork):
        if artwork not in self.__cart:
            raise ValueError("Artwork is not in cart")
        self.__cart.remove(artwork)

    def clear_cart(self):
        self.__cart.clear()

    def add_order(self, order):
        self.__orders.append(order)


if __name__ == "__main__":
    from classes.artwork import Artwork

    try:
        c = Customer("Amina Hassan", "amina@gmail.com")
        art = Artwork("Silent Horizons", "Painting", "medium", 45000)
        c.add_to_cart(art)
        print(len(c.cart))
        c.remove_from_cart(art)
        print(len(c.cart))
        c.add_to_cart(art)
        c.add_to_cart(art)
    except ValueError as e:
        print(f"error: {e}")