import math

from classes.artwork import Artwork


def ask_text(prompt, current=None):
    if current is not None:
        prompt = f"{prompt} [{current}]: "
    else:
        prompt = f"{prompt}: "
    while True:
        text = input(prompt).strip()
        if text:
            return text
        if current is not None:
            return current
        print("This field is required.")


def ask_id(prompt):
    return ask_text(prompt).upper()


def ask_int(prompt):
    while True:
        text = input(f"{prompt}: ").strip()
        try:
            return int(text)
        except ValueError:
            print("Please enter a whole number.")


def ask_price(prompt, current=None):
    if current is not None:
        prompt = f"{prompt} [{current}]: "
    else:
        prompt = f"{prompt}: "
    while True:
        text = input(prompt).strip()
        if not text and current is not None:
            return current
        try:
            number = float(text)
        except ValueError:
            print("Please enter a number.")
            continue
        if not math.isfinite(number) or number <= 0:
            print("Price must be a number greater than 0.")
            continue
        if number == int(number):
            number = int(number)
        return number


def ask_choice(prompt, options, current=None):
    print(prompt)
    for number, option in enumerate(options, 1):
        print(f"  {number}. {option}")
    while True:
        text = input("Choose a number: ").strip()
        if not text and current is not None:
            return current
        try:
            index = int(text)
        except ValueError:
            print("Please enter a number from the list.")
            continue
        if 1 <= index <= len(options):
            return options[index - 1]
        print(f"Please choose a number from 1 to {len(options)}.")


def ask_yes_no(prompt):
    while True:
        answer = input(f"{prompt} (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please type y or n.")


def show_artists(artists):
    if not artists:
        print("No artists found.")
        return
    print(f"{'ID':<6} {'NAME':<22} {'SPECIALTY':<14} LOCATION")
    for a in artists:
        print(f"{a.id:<6} {a.name:<22} {a.specialty:<14} {a.location}")


def show_customers(customers):
    if not customers:
        print("No customers found.")
        return
    print(f"{'ID':<6} {'NAME':<22} {'EMAIL':<28} CART")
    for c in customers:
        print(f"{c.id:<6} {c.name:<22} {c.email:<28} {len(c.cart)}")


def show_artworks(gallery, artworks):
    if not artworks:
        print("No artworks found.")
        return
    print(f"{'ID':<4} {'TITLE':<22} {'ARTIST':<18} {'CATEGORY':<11} {'SIZE':<7} {'PRICE':>9}  STATUS")
    for w in artworks:
        artist = gallery.find_artist(w.artist_id).name
        status = "available" if w.available else "sold"
        print(f"{w.id:<4} {w.title:<22} {artist:<18} {w.category:<11} {w.size:<7} {w.price:>9}  {status}")


def show_orders(orders):
    if not orders:
        print("No orders found.")
        return
    print(f"{'ID':<6} {'CUSTOMER':<9} {'ITEMS':<6} {'TOTAL':>9}  {'DATE':<11} STATUS")
    for o in orders:
        print(f"{o.id:<6} {o.customer_id:<9} {len(o.artwork_ids):<6} {o.total:>9}  {o.order_date:<11} {o.status}")


def shop_menu(gallery):
    while True:
        print("\n-- SHOP NOW --")
        print("  1. View artworks")
        print("  2. Add artwork")
        print("  3. Update artwork")
        print("  4. Remove artwork")
        print("  0. Back")
        choice = input("Choose an option: ").strip()

        if choice == "0":
            return

        try:
            if choice == "1":
                show_artworks(gallery, gallery.artworks)

            elif choice == "2":
                show_artists(gallery.artists)
                artist = gallery.find_artist(ask_id("Artist ID"))
                title = ask_text("Title")
                category = ask_text("Category")
                size = ask_choice("Size:", Artwork.SIZE)
                price = ask_price("Price (KES)")
                artwork = gallery.add_artwork(title, artist.id, category, size, price)
                print(f"Artwork added (ID {artwork.id}).")

            elif choice == "3":
                artwork = gallery.find_artwork(ask_int("Artwork ID"))
                title = ask_text("Title", artwork.title)
                category = ask_text("Category", artwork.category)
                size = ask_choice("Size:", Artwork.SIZE, artwork.size)
                price = ask_price("Price (KES)", artwork.price)
                gallery.update_artwork(artwork.id, title, category, size, price)
                print("Artwork updated.")

            elif choice == "4":
                artwork = gallery.find_artwork(ask_int("Artwork ID"))
                if ask_yes_no(f"Remove '{artwork.title}'"):
                    gallery.delete_artwork(artwork.id)
                    print("Artwork removed.")

            else:
                print("Invalid option.")

        except ValueError as error:
            print(f"Error: {error}")


def artist_menu(gallery):
    while True:
        print("\n-- ARTISTS --")
        print("  1. View artists")
        print("  2. Add artist")
        print("  3. Update artist")
        print("  4. Remove artist")
        print("  0. Back")
        choice = input("Choose an option: ").strip()

        if choice == "0":
            return

        try:
            if choice == "1":
                show_artists(gallery.artists)

            elif choice == "2":
                name = ask_text("Name")
                email = ask_text("Email")
                bio = ask_text("Bio")
                location = ask_text("Location")
                specialty = ask_text("Specialty")
                artist = gallery.add_artist(name, email, bio, location, specialty)
                print(f"Artist added (ID {artist.id}).")

            elif choice == "3":
                artist = gallery.find_artist(ask_id("Artist ID"))
                name = ask_text("Name", artist.name)
                email = ask_text("Email", artist.email)
                bio = ask_text("Bio", artist.bio)
                location = ask_text("Location", artist.location)
                specialty = ask_text("Specialty", artist.specialty)
                gallery.update_artist(artist.id, name, email, bio, location, specialty)
                print("Artist updated.")

            elif choice == "4":
                artist = gallery.find_artist(ask_id("Artist ID"))
                if ask_yes_no(f"Remove '{artist.name}'"):
                    gallery.delete_artist(artist.id)
                    print("Artist removed.")

            else:
                print("Invalid option.")

        except ValueError as error:
            print(f"Error: {error}")


def customer_menu(gallery):
    while True:
        print("\n-- CUSTOMERS --")
        print("  1. View customers")
        print("  2. Add customer")
        print("  3. Update customer")
        print("  4. Remove customer")
        print("  0. Back")
        choice = input("Choose an option: ").strip()

        if choice == "0":
            return

        try:
            if choice == "1":
                show_customers(gallery.customers)

            elif choice == "2":
                name = ask_text("Name")
                email = ask_text("Email")
                customer = gallery.add_customer(name, email)
                print(f"Customer added (ID {customer.id}).")

            elif choice == "3":
                customer = gallery.find_customer(ask_id("Customer ID"))
                name = ask_text("Name", customer.name)
                email = ask_text("Email", customer.email)
                gallery.update_customer(customer.id, name, email)
                print("Customer updated.")

            elif choice == "4":
                customer = gallery.find_customer(ask_id("Customer ID"))
                if ask_yes_no(f"Remove '{customer.name}'"):
                    gallery.delete_customer(customer.id)
                    print("Customer removed.")

            else:
                print("Invalid option.")

        except ValueError as error:
            print(f"Error: {error}")


def cart_menu(gallery):
    show_customers(gallery.customers)
    try:
        customer = gallery.find_customer(ask_id("Customer ID"))
    except ValueError as error:
        print(f"Error: {error}")
        return

    while True:
        print(f"\n-- CART ({customer.name}) --")
        print("  1. View cart")
        print("  2. Add artwork to cart")
        print("  3. Remove artwork from cart")
        print("  4. Checkout")
        print("  0. Back")
        choice = input("Choose an option: ").strip()

        if choice == "0":
            return

        try:
            if choice == "1":
                artworks, total = gallery.view_cart(customer.id)
                show_artworks(gallery, artworks)
                print(f"Total: KES {total}")

            elif choice == "2":
                available = []
                for artwork in gallery.artworks:
                    if artwork.available:
                        available.append(artwork)
                show_artworks(gallery, available)
                gallery.add_to_cart(customer.id, ask_int("Artwork ID"))
                print("Added to cart.")

            elif choice == "3":
                gallery.remove_from_cart(customer.id, ask_int("Artwork ID"))
                print("Removed from cart.")

            elif choice == "4":
                artworks, total = gallery.view_cart(customer.id)
                if not artworks:
                    print("Cart is empty.")
                else:
                    show_artworks(gallery, artworks)
                    print(f"Total: KES {total}")
                    if ask_yes_no("Checkout"):
                        order, skipped = gallery.checkout(customer.id)
                        for title in skipped:
                            print(f"Skipped (already sold): {title}")
                        print(f"Order {order.id} placed. Total: KES {order.total}")

            else:
                print("Invalid option.")

        except ValueError as error:
            print(f"Error: {error}")


def order_menu(gallery):
    while True:
        print("\n-- ORDERS --")
        print("  1. View orders")
        print("  2. Mark an order as paid")
        print("  0. Back")
        choice = input("Choose an option: ").strip()

        if choice == "0":
            return

        try:
            if choice == "1":
                show_orders(gallery.orders)

            elif choice == "2":
                show_orders(gallery.orders)
                order = gallery.pay_order(ask_id("Order ID"))
                print(f"Order {order.id} marked as paid.")

            else:
                print("Invalid option.")

        except ValueError as error:
            print(f"Error: {error}")


def run(gallery):
    while True:
        print("\n--WELCOME TO ART GALORE--")
        print("  1. Shop (artworks)")
        print("  2. Artists")
        print("  3. Customers")
        print("  4. Cart")
        print("  5. Orders")
        print("  0. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            shop_menu(gallery)
        elif choice == "2":
            artist_menu(gallery)
        elif choice == "3":
            customer_menu(gallery)
        elif choice == "4":
            cart_menu(gallery)
        elif choice == "5":
            order_menu(gallery)
        elif choice == "0":
            print("Goodbye!")
            return
        else:
            print("Invalid option.")