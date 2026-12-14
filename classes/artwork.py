class Artwork:

    SIZE = ["small", "medium", "large"]

    def __init__(self,id , title, artist_id, category, size, price):
        self.id = id
        self.title = title
        self.artist_id = artist_id
        self.category = category
        self.size = size
        self.price = price
        self.__available = True

    @property
    def size(self):
        return self.__size

    @size.setter
    def size(self, size):
        size = size.strip().lower()

        if size not in Artwork.SIZE:
            raise ValueError("Price must be small large or medium")

        self.__size = size

    @property
    def price(self):
        return self.__price 

    @price.setter
    def price(self, price):
        if not isinstance(price, (int, float)) or isinstance(price, bool):
            raise ValueError("Price must be a number")
        elif price <= 0:
            raise ValueError("Price cannot be negative or zero")

        self.__price = price 

    @property
    def available(self):
        return self.__available

    def mark_sold(self):
        if not self.__available:
            raise ValueError("Artwork is sold out")
        
        self.__available = False

    def __str__(self):
        return(
            f"Title:     {self.title}\n"
            f"Category:  {self.category}\n"
            f"Size:      {self.size}\n"
            f"Price:     KES {self.price}\n"
            f"Available: {self.available}\n"
        )
    
if __name__ == "__main__":
    try:
        art = Artwork(1, "Silent Horizons", 1, "Painting", " Medium ", 45000)
        print(art)
        art.mark_sold()
        print(art.available)
        art.mark_sold()
    except ValueError as e:
        print(f"error: {e}")