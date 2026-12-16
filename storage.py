import json

from classes.artist import Artist
from classes.customer import Customer
from classes.artwork import Artwork
from classes.order import Order

DB_FILE = "db.json"


def read_db():
    try:
        with open(DB_FILE, "r") as file:
            db = json.load(file)
    except FileNotFoundError:
        db = {}

    for name in ("artists", "customers"):
        if name not in db:
            db[name] = []
    return db


def save_list(name, items):
    db = read_db()
    db[name] = items
    with open(DB_FILE, "w") as file:
        json.dump(db, file, indent=4)


def load_list(name):
    return read_db()[name]


def save_artists(artists):
    data = []
    for a in artists:
        artworks = []
        for w in a.artworks:
            artworks.append({
                "title": w.title,
                "category": w.category,
                "size": w.size,
                "price": w.price,
                "available": w.available,
            })
        data.append({
            "name": a.name,
            "email": a.email,
            "bio": a.bio,
            "location": a.location,
            "specialty": a.specialty,
            "artworks": artworks,
        })
    save_list("artists", data)


def load_artists():
    artists = []
    for d in load_list("artists"):
        artist = Artist(d["name"], d["email"], d["bio"], d["location"], d["specialty"])
        for w in d["artworks"]:
            artwork = Artwork(w["title"], w["category"], w["size"], w["price"])
            if not w["available"]:
                artwork.mark_sold()
            artist.add_artwork(artwork)
        artists.append(artist)
    return artists


def save_customers(customers):
    data = []
    for c in customers:
        cart = []
        for w in c.cart:
            cart.append(w.title)

        orders = []
        for o in c.orders:
            titles = []
            for w in o.artworks:
                titles.append(w.title)
            orders.append({
                "artworks": titles,
                "total": o.total,
                "order_date": o.order_date,
                "status": o.status,
            })

        data.append({
            "name": c.name,
            "email": c.email,
            "cart": cart,
            "orders": orders,
        })
    save_list("customers", data)


def load_customers(artworks):
    by_title = {}
    for w in artworks:
        by_title[w.title] = w

    customers = []
    for d in load_list("customers"):
        customer = Customer(d["name"], d["email"])
        for title in d["cart"]:
            customer.add_to_cart(by_title[title])
        for o in d["orders"]:
            items = []
            for title in o["artworks"]:
                items.append(by_title[title])
            customer.add_order(Order(items, o["total"], o["order_date"], o["status"]))
        customers.append(customer)
    return customers