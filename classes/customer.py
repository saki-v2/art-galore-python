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

