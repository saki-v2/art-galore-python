import storage
from classes.artist import Artist
from classes.customer import Customer
from classes.artwork import Artwork
from classes.order import Order

class Gallery:

    def __init__(self):
        self.artists = storage.load_artists()
        self.customers = storage.load_customers()
        self.artworks = storage.load_artworks()
        self.orders = storage.load_orders()

    def next_id(self, items):
        highest = 0
        for item in items:
            if item.id > highest:
                highest = item.id
        return highest + 1

    def next_text_id(self, items, prefix):
        highest = 0
        for item in items:
            number = int(item.id[len(prefix):])
            if number > highest:
                highest = number
        return f"{prefix}{highest + 1:03d}"

    def find_artist(self, artist_id):
        for artist in self.artists:
            if artist.id == artist_id:
                return artist
        raise ValueError("Artist not found")

    def find_customer(self, customer_id):
        for customer in self.customers:
            if customer.id == customer_id:
                return customer
        raise ValueError("Customer not found")

    def find_artwork(self, artwork_id):
        for artwork in self.artworks:
            if artwork.id == artwork_id:
                return artwork
        raise ValueError("Artwork not found")

    def find_order(self, order_id):
        for order in self.orders:
            if order.id == order_id:
                return order
        raise ValueError("Order not found")

    def add_artist(self, name, email, bio, location, specialty):
        artist = Artist(self.next_text_id(self.artists, "A"),
                        name, email, bio, location, specialty)
        self.artists.append(artist)
        storage.save_artists(self.artists)
        return artist

    def update_artist(self, artist_id, name, email, bio, location, specialty):
        artist = self.find_artist(artist_id)
        Artist(artist.id, name, email, bio, location, specialty)
        artist.name = name
        artist.email = email
        artist.bio = bio
        artist.location = location
        artist.specialty = specialty
        storage.save_artists(self.artists)
        return artist

    def delete_artist(self, artist_id):
        artist = self.find_artist(artist_id)
        if self.artworks_by_artist(artist_id):
            raise ValueError("Artist still has artworks")
        self.artists.remove(artist)
        storage.save_artists(self.artists)

    def artworks_by_artist(self, artist_id):
        found = []
        for artwork in self.artworks:
            if artwork.artist_id == artist_id:
                found.append(artwork)
        return found

    def add_customer(self, name, email):
        customer = Customer(self.next_text_id(self.customers, "C"), name, email)
        self.customers.append(customer)
        storage.save_customers(self.customers)
        return customer

    def update_customer(self, customer_id, name, email):
        customer = self.find_customer(customer_id)
        Customer(customer.id, name, email)
        customer.name = name
        customer.email = email
        storage.save_customers(self.customers)
        return customer

    def delete_customer(self, customer_id):
        customer = self.find_customer(customer_id)
        if self.orders_by_customer(customer_id):
            raise ValueError("Customer still has orders")
        self.customers.remove(customer)
        storage.save_customers(self.customers)

    def orders_by_customer(self, customer_id):
        found = []
        for order in self.orders:
            if order.customer_id == customer_id:
                found.append(order)
        return found

    def add_artwork(self, title, artist_id, category, size, price):
        self.find_artist(artist_id)
        artwork = Artwork(self.next_id(self.artworks),
                          title, artist_id, category, size, price)
        self.artworks.append(artwork)
        storage.save_artworks(self.artworks)
        return artwork

    def update_artwork(self, artwork_id, title, category, size, price):
        artwork = self.find_artwork(artwork_id)
        Artwork(artwork.id, title, artwork.artist_id, category, size, price)
        artwork.title = title
        artwork.category = category
        artwork.size = size
        artwork.price = price
        storage.save_artworks(self.artworks)
        return artwork

    def delete_artwork(self, artwork_id):
        artwork = self.find_artwork(artwork_id)
        for order in self.orders:
            if artwork_id in order.artwork_ids:
                raise ValueError("Artwork is part of an order")
        for customer in self.customers:
            if artwork_id in customer.cart:
                customer.remove_from_cart(artwork_id)
        self.artworks.remove(artwork)
        storage.save_artworks(self.artworks)
        storage.save_customers(self.customers)

    def add_to_cart(self, customer_id, artwork_id):
        customer = self.find_customer(customer_id)
        artwork = self.find_artwork(artwork_id)
        if not artwork.available:
            raise ValueError("Artwork is sold")
        customer.add_to_cart(artwork_id)
        storage.save_customers(self.customers)

    def remove_from_cart(self, customer_id, artwork_id):
        customer = self.find_customer(customer_id)
        customer.remove_from_cart(artwork_id)
        storage.save_customers(self.customers)

    def view_cart(self, customer_id):
        customer = self.find_customer(customer_id)
        artworks = []
        total = 0
        for artwork_id in customer.cart:
            artwork = self.find_artwork(artwork_id)
            artworks.append(artwork)
            total += artwork.price
        return artworks, total

    def checkout(self, customer_id):
        customer = self.find_customer(customer_id)
        if not customer.cart:
            raise ValueError("Cart is empty")

        buying = []
        skipped = []
        for artwork_id in customer.cart:
            artwork = self.find_artwork(artwork_id)
            if artwork.available:
                buying.append(artwork)
            else:
                skipped.append(artwork.title)

        if not buying:
            customer.clear_cart()
            storage.save_customers(self.customers)
            raise ValueError("None of the pieces in the cart are available any more")

        total = 0
        ids = []
        for artwork in buying:
            total += artwork.price
            ids.append(artwork.id)

        order = Order(self.next_text_id(self.orders, "O"), customer_id, ids, total)

        for artwork in buying:
            artwork.mark_sold()
        customer.clear_cart()

        self.orders.append(order)
        storage.save_orders(self.orders)
        storage.save_artworks(self.artworks)
        storage.save_customers(self.customers)
        return order, skipped

    def pay_order(self, order_id):
        order = self.find_order(order_id)
        order.mark_paid()
        storage.save_orders(self.orders)
        return order