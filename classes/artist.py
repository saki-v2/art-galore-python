from classes.person import Person

class Artist(Person):
    def __init__(self, name, email, bio, location, specialty):
        super().__init__(name, email)
        self.bio = bio
        self.location = location
        self.specialty = specialty
        self.__artworks = []

    @property
    def artworks(self):
        return list(self.__artworks)

    def add_artwork(self, artwork):
        self.__artworks.append(artwork)

    def remove_artwork(self, artwork):
        if artwork not in self.__artworks:
            raise ValueError("Artwork not found")
        self.__artworks.remove(artwork)

    def __str__(self):
        return (
            f"Name:       {self.name}\n"
            f"Email:      {self.email}\n"
            f"Specialty:  {self.specialty}\n"
            f"Location:   {self.location}\n"
            f"Bio:        {self.bio}\n"
        )


if __name__ == "__main__":
    from classes.artwork import Artwork

    try:
        a = Artist("Wanjiru Kamau", "wanjiru@gmail.com", "Oil painter", "Nairobi", "Painting")
        a.add_artwork(Artwork("Silent Horizons", "Painting", "medium", 45000))
        print(a)
        print(len(a.artworks))
    except ValueError as e:
        print(f"error: {e}")