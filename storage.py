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
    except (FileNotFoundError, json.JSONDecodeError):
        db = {}

    if not isinstance(db, dict):
        db = {}

    for name in ("artists", "customers", "artworks", "orders"):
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
        data.append({
            "id": a.id,
            "name": a.name,
            "email": a.email,
            "bio": a.bio,
            "location": a.location,
            "specialty": a.specialty,
        })
    save_list("artists", data)


def load_artists():
    artists = []
    for d in load_list("artists"):
        artists.append(Artist(
            d["id"],
            d["name"],
            d["email"],
            d["bio"],
            d["location"],
            d["specialty"]
        ))
    return artists


def save_customers(customers):
    data = []
    for c in customers:
        data.append({
            "id": c.id,
            "name": c.name,
            "email": c.email,
            "cart": c.cart,
        })
    save_list("customers", data)


def load_customers():
    customers = []
    for d in load_list("customers"):
        customer = Customer(d["id"], d["name"], d["email"])
        for artwork_id in d["cart"]:
            customer.add_to_cart(artwork_id)
        customers.append(customer)
    return customers


def save_artworks(artworks):
    data = []
    for a in artworks:
        data.append({
            "id": a.id,
            "title": a.title,
            "artist_id": a.artist_id,
            "category": a.category,
            "size": a.size,
            "price": a.price,
            "available": a.available,
        })
    save_list("artworks", data)


def load_artworks():
    artworks = []
    for d in load_list("artworks"):
        artwork = Artwork(
            d["id"],
            d["title"],
            d["artist_id"],
            d["category"],
            d["size"],
            d["price"]
        )
        if not d["available"]:
            artwork.mark_sold()
        artworks.append(artwork)
    return artworks


def save_orders(orders):
    data = []
    for o in orders:
        data.append({
            "id": o.id,
            "customer_id": o.customer_id,
            "artwork_ids": o.artwork_ids,
            "total": o.total,
            "order_date": o.order_date,
            "status": o.status,
        })
    save_list("orders", data)


def load_orders():
    orders = []
    for d in load_list("orders"):
        orders.append(Order(
            d["id"],
            d["customer_id"],
            d["artwork_ids"],
            d["total"],
            d["order_date"],
            d["status"]
        ))
    return orders