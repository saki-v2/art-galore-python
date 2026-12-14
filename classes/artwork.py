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
        size = size.strip.lowercase()

        if not Artwork.SIZE:
            raise ValueError("Price must be small large or medium")

        self.__size = size

