# ART GALORE
Art galore is a python cli app that aid art business n managing artists, customer, artworks and the orders. Customers can app pieces to add and buy in one order. all data is saved in a single json file (db.json) so that nothing is lost on exiting the app

# FEATURES
    View and add artists
    View, add, update the price of, and remove artworks
    View and add customers
    Add artworks to a customer's cart and view the cart with its total
    Check out: the cart becomes an order and the pieces are marked as sold
    View orders and mark an order as paid
    Input checks and clear error messages (the app never crashes on bad input)
    Data saved automatically in db.json

# SETUP
Clone or fownload the project dir
Open the project fodler in the terminal
Run the code 
    python3 main.py
on running the code the cli interface will be loaded

# OOP CONCEPTS 
    Class -> What it represents
    Person	-> A person, with a name and an email. Parent of Artist and Customer
    Artist	-> A person who makes artworks
    Customer	-> A person who buys artworks
    Artwork	-> A piece of art for sale
    Order	-> A purchase made by a customer, containing one or more artworks

# INHERITANCE

This is the acquiring of attributes and methods from a parent class to a child class 
For this case, Person is the parent class and we have two classes that is Customer and Artists inheriting from it 
Person holds what every person has: a name and an email, each with its own checks. These are written once.
Artist and Customer call super().__init__(name, email) to reuse them, and then add their own attributes.

# ENCAPSULATION

Important data is private (the attribute name starts with a double underscore) and can only be read or changed through properties and methods that check the value first.
We have quite a number of instances where we are implementing this 
For example in the Person class we have the name and email data protected by using encapsulation to ensure the data entered is right and correct else an error is raised

# ONE TO MANY 
one object linked to many objects in other classes

One artist has many artworks. Each Artist holds a list of its Artwork objects.
One customer has many orders. Each Customer holds a list of its Order objects.
One order contains many artworks. Each Order holds a list of the Artwork objects bought.

# MANY TO MANY
many objects one one side connected to many on the other side

Customers and artworks, through the cart. One customer can have many artworks in their cart, and the same artwork can sit in many customers' carts at the same time.