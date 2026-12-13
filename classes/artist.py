from classes.person import Person

class Artist(Person):
    def __init__(self, id, name, email, bio, location, specialty):
        super().__init__(id, name, email)
        self.bio = bio
        self.location = location
        self.specialty = specialty

    def __str__(self):
        return (
            f"Name:       {self.name}\n"
            f"Email:      {self.email}\n"
            f"Specialty:  {self.specialty}\n"
            f"Location:   {self.location}\n"
            f"Bio:        {self.bio}\n"
        )



if __name__ == "__main__":

    try:
        a = Artist(1, "Wanjiru Kamau", "wanjiru@gmail.com", "Oil painter", "Nairobi", "Painting")
        print(a)
        print(a.name, a.email, a.specialty)
    except ValueError as e:
        print(f"error: {e}")