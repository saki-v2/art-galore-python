import storage
from classes.artist import Artist
from classes.customer import Customer
from classes.artwork import Artwork
from classes.order import Order


class Gallery:

    def __init__(self):
        self.artists = storage.load_artists()
        self.customers = storage.load_customers(self.all_artworks())

    def all_artworks(self):
        artworks = []
        for artist in self.artists:
            for artwork in artist.artworks:
                artworks.append(artwork)
        return artworks

    def all_orders(self):
        pairs = []
        for customer in self.customers:
            for order in customer.orders:
                pairs.append((customer, order))
        return pairs

    def find_owner(self, artwork):
        for artist in self.artists:
            if artwork in artist.artworks:
                return artist
        raise ValueError("Artwork not found")

    def check_title(self, title, current=None):
        for artwork in self.all_artworks():
            if artwork is not current and artwork.title.lower() == title.strip().lower():
                raise ValueError("An artwork with that title already exists")

    def add_artist(self, name, email, bio, location, specialty):
        artist = Artist(name, email, bio, location, specialty)
        self.artists.append(artist)
        storage.save_artists(self.artists)
        return artist

    def update_artist(self, artist, name, email, bio, location, specialty):
        Artist(name, email, bio, location, specialty)
        artist.name = name
        artist.email = email
        artist.bio = bio
        artist.location = location
        artist.specialty = specialty
        storage.save_artists(self.artists)

    def delete_artist(self, artist):
        if artist.artworks:
            raise ValueError("Artist still has artworks")
        self.artists.remove(artist)
        storage.save_artists(self.artists)

    def add_customer(self, name, email):
        customer = Customer(name, email)
        self.customers.append(customer)
        storage.save_customers(self.customers)
        return customer

    def update_customer(self, customer, name, email):
        Customer(name, email)
        customer.name = name
        customer.email = email
        storage.save_customers(self.customers)

    def delete_customer(self, customer):
        if customer.orders:
            raise ValueError("Customer still has orders")
        self.customers.remove(customer)
        storage.save_customers(self.customers)

    def add_artwork(self, artist, title, category, size, price):
        self.check_title(title)
        artwork = Artwork(title, category, size, price)
        artist.add_artwork(artwork)
        storage.save_artists(self.artists)
        return artwork

    def update_artwork(self, artwork, title, category, size, price):
        self.check_title(title, artwork)
        Artwork(title, category, size, price)
        artwork.title = title
        artwork.category = category
        artwork.size = size
        artwork.price = price
        storage.save_artists(self.artists)
        storage.save_customers(self.customers)

    def delete_artwork(self, artwork):
        for customer, order in self.all_orders():
            if artwork in order.artworks:
                raise ValueError("Artwork is part of an order")
        for customer in self.customers:
            if artwork in customer.cart:
                customer.remove_from_cart(artwork)
        self.find_owner(artwork).remove_artwork(artwork)
        storage.save_artists(self.artists)
        storage.save_customers(self.customers)

    def add_to_cart(self, customer, artwork):
        if not artwork.available:
            raise ValueError("Artwork is sold")
        customer.add_to_cart(artwork)
        storage.save_customers(self.customers)

    def remove_from_cart(self, customer, artwork):
        customer.remove_from_cart(artwork)
        storage.save_customers(self.customers)

    def cart_total(self, customer):
        total = 0
        for artwork in customer.cart:
            total += artwork.price
        return total

    def checkout(self, customer):
        if not customer.cart:
            raise ValueError("Cart is empty")

        buying = []
        skipped = []
        for artwork in customer.cart:
            if artwork.available:
                buying.append(artwork)
            else:
                skipped.append(artwork.title)

        if not buying:
            customer.clear_cart()
            storage.save_customers(self.customers)
            raise ValueError("None of the pieces in the cart are available any more")

        total = 0
        for artwork in buying:
            total += artwork.price

        order = Order(buying, total)

        for artwork in buying:
            artwork.mark_sold()
        customer.clear_cart()
        customer.add_order(order)

        storage.save_artists(self.artists)
        storage.save_customers(self.customers)
        return order, skipped

    def pay_order(self, order):
        order.mark_paid()
        storage.save_customers(self.customers)