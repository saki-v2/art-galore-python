def show_artists(artists):
    if not artists:
        print("Nothing here yet.")
    for i in range(len(artists)):
        a = artists[i]
        print(f"{i + 1}. {a.name} - {a.specialty}, {a.location}")


def show_customers(customers):
    if not customers:
        print("Nothing here yet.")
    for i in range(len(customers)):
        c = customers[i]
        print(f"{i + 1}. {c.name} - {c.email}")


def show_artworks(gallery, artworks):
    if not artworks:
        print("Nothing here yet.")
    for i in range(len(artworks)):
        w = artworks[i]
        status = "available"
        if not w.available:
            status = "sold"
        artist = gallery.find_owner(w).name
        print(f"{i + 1}. {w.title} by {artist} - {w.size}, KES {w.price} ({status})")


def show_orders(orders):
    if not orders:
        print("Nothing here yet.")
    for i in range(len(orders)):
        customer = orders[i][0]
        order = orders[i][1]
        print(f"{i + 1}. {customer.name} - {len(order.artworks)} piece(s), KES {order.total}, {order.status}")


def choose(items):
    if not items:
        return None
    while True:
        text = input("Enter the number: ")
        if text.isdigit() and 1 <= int(text) <= len(items):
            return items[int(text) - 1]
        print("Please enter a number from the list.")


def ask_price():
    while True:
        text = input("Price (KES): ")
        if text.isdigit() and int(text) > 0:
            return int(text)
        print("Please enter a whole number above 0.")


def add_artist(gallery):
    name = input("Name: ")
    email = input("Email: ")
    bio = input("Bio: ")
    location = input("Location: ")
    specialty = input("Specialty: ")
    gallery.add_artist(name, email, bio, location, specialty)
    print("Artist added.")


def add_customer(gallery):
    name = input("Name: ")
    email = input("Email: ")
    gallery.add_customer(name, email)
    print("Customer added.")


def add_artwork(gallery):
    show_artists(gallery.artists)
    artist = choose(gallery.artists)
    if artist:
        title = input("Title: ")
        category = input("Category: ")
        size = input("Size (small, medium or large): ")
        price = ask_price()
        gallery.add_artwork(artist, title, category, size, price)
        print("Artwork added.")


def update_price(gallery):
    artworks = gallery.all_artworks()
    show_artworks(gallery, artworks)
    artwork = choose(artworks)
    if artwork:
        price = ask_price()
        gallery.update_artwork(artwork, artwork.title, artwork.category, artwork.size, price)
        print("Price updated.")


def remove_artwork(gallery):
    artworks = gallery.all_artworks()
    show_artworks(gallery, artworks)
    artwork = choose(artworks)
    if artwork:
        gallery.delete_artwork(artwork)
        print("Artwork removed.")


def add_to_cart(gallery):
    show_customers(gallery.customers)
    customer = choose(gallery.customers)
    if customer:
        available = []
        for artwork in gallery.all_artworks():
            if artwork.available:
                available.append(artwork)
        show_artworks(gallery, available)
        artwork = choose(available)
        if artwork:
            gallery.add_to_cart(customer, artwork)
            print("Added to cart.")


def view_cart(gallery):
    show_customers(gallery.customers)
    customer = choose(gallery.customers)
    if customer:
        show_artworks(gallery, customer.cart)
        print(f"Total: KES {gallery.cart_total(customer)}")


def checkout(gallery):
    show_customers(gallery.customers)
    customer = choose(gallery.customers)
    if customer:
        order, skipped = gallery.checkout(customer)
        print(f"Order placed. Total: KES {order.total}")
        for title in skipped:
            print(f"Skipped (already sold): {title}")


def pay_order(gallery):
    orders = gallery.all_orders()
    show_orders(orders)
    pair = choose(orders)
    if pair:
        gallery.pay_order(pair[1])
        print("Order marked as paid.")


def run(gallery):
    print(f"Loaded {len(gallery.artists)} artists, {len(gallery.customers)} customers "
          f"and {len(gallery.all_artworks())} artworks.")

    while True:
        print("\n--WELCOME TO ART GALORE--")
        print("  1. View artists")
        print("  2. Add artist")
        print("  3. View artworks")
        print("  4. Add artwork")
        print("  5. Update artwork price")
        print("  6. Remove artwork")
        print("  7. View customers")
        print("  8. Add customer")
        print("  9. Add artwork to cart")
        print(" 10. View cart")
        print(" 11. Checkout")
        print(" 12. View orders")
        print(" 13. Mark an order as paid")
        print("  0. Exit")
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                show_artists(gallery.artists)
            elif choice == "2":
                add_artist(gallery)
            elif choice == "3":
                show_artworks(gallery, gallery.all_artworks())
            elif choice == "4":
                add_artwork(gallery)
            elif choice == "5":
                update_price(gallery)
            elif choice == "6":
                remove_artwork(gallery)
            elif choice == "7":
                show_customers(gallery.customers)
            elif choice == "8":
                add_customer(gallery)
            elif choice == "9":
                add_to_cart(gallery)
            elif choice == "10":
                view_cart(gallery)
            elif choice == "11":
                checkout(gallery)
            elif choice == "12":
                show_orders(gallery.all_orders())
            elif choice == "13":
                pay_order(gallery)
            elif choice == "0":
                print("Thank you for visiting Art Galore!")
                return
            else:
                print("Invalid option.")
        except ValueError as error:
            print(f"Error: {error}")