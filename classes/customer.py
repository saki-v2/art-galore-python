from classes.person import Person

class Customer(Person):
    def __init__(self, id, name, email):
        super().__init__(id, name, email)
        self.__cart = []


    @property
    def cart(self):
        return list(self.__cart)

    def add_to_cart(self, artwork_id):
        if artwork_id in self.__cart:
            raise ValueError("Artwork is already in cart")
        else:
            self.__cart.append(artwork_id)

    def remove_from_cart(self, artwork_id):
        if artwork_id not in self.__cart:
            raise ValueError("artwork is not in Cart")
        else:
            self.__cart.remove(artwork_id)

    def clear_cart(self):
        self.__cart.clear()


if __name__ == "__main__":
    try:
        c = Customer(1, "Amina Hassan", "amina@gmail.com")
        c.add_to_cart(4)
        c.add_to_cart(9)
        print(c.cart)      
        c.remove_from_cart(9)
        print(c.cart)      
        c.clear_cart() 
        print(c.cart)       
        c.add_to_cart(4)
        c.add_to_cart(4)   
    except ValueError as e:
        print(f"error: {e}")